# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy"]
# ///
"""Narração de um lote inteiro, com escolha automática da melhor tomada por nota objetiva.

Uso:
  uv run scripts/voz_lote.py <roteiros.json> <voice_id> <rotulo> [--ids a,b|all] [--tomadas 2]
                              [--modelo eleven_v4] [--estabilidade 0.3] [--minimo 85]

Para cada criativo:
  1. voz_dirigida.py bloco (texto de falas_dirigidas; gere antes com voz_dirigir.py)
  2. mlx_whisper com o tempo de cada palavra
  3. voz_regua.py (entonação) e voz_avaliar.py (palavras certas)
  4. voz_pronuncia.py (palavras que a voz erra sem o Whisper perceber, como "IA")
  5. nota = voz_nota.py, só entre as tomadas com fidelidade ≥ 0,95 e pronúncia certa
  6. grava voz/<id>/escolha.json com a tomada vencedora; abaixo de --minimo, marca "refazer"
Tomadas que já existem não são geradas de novo (não gastam crédito).
"""
import json, re, subprocess, sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "scripts"))
from voz_nota import nota  # noqa: E402


def pausas_de_lista(wav, pj, dirigido):
    """Silêncios (>= 40 ms, -40 dB do pico) entre o 1º e o último item de cada lista marcada com [short pause]."""
    import numpy as np, wave
    with wave.open(str(wav)) as f:
        sr, n, ch, sw = f.getframerate(), f.getnframes(), f.getnchannels(), f.getsampwidth()
        y = np.frombuffer(f.readframes(n), dtype={2: np.int16, 4: np.int32}[sw]).astype(float)
    y = y.reshape(-1, ch).mean(1)
    hop = int(0.01 * sr)
    e = np.sqrt(np.convolve(y ** 2, np.ones(hop) / hop, "same"))[::hop]
    lim = 10 ** (-40 / 20) * e.max()
    lp = lambda x: re.sub(r"[^\wÀ-ú]", "", x).lower()
    w = [x for s in json.loads(Path(pj).read_text())["segments"] for x in s["words"]]
    lw = [lp(x["word"]) for x in w]
    pausas = []
    for f in dirigido:
        if f.count("[short pause]") < 2:
            continue
        partes = [re.sub(r"\[.*?\]", "", p).strip() for p in f.split("[short pause]")]
        partes = [p for p in partes if p]
        try:
            ia = lw.index(lp(partes[0].split()[0])); ib = next(k for k in range(ia, len(lw)) if lw[k] == lp(partes[-1].split()[-1]))
        except (ValueError, StopIteration):
            continue
        run = 0
        for k in range(int(w[ia]["start"] * 100), min(len(e), int(w[ib]["end"] * 100))):
            if e[k] < lim:
                run += 1
            else:
                if run >= 4:
                    pausas.append(run * 10)
                run = 0
    return pausas


def rodar(cmd, **kw):
    return subprocess.run(cmd, cwd=RAIZ, capture_output=True, text=True, **kw)


def opt(nome, padrao):
    return sys.argv[sys.argv.index(nome) + 1] if nome in sys.argv else padrao


def main():
    if len(sys.argv) < 4:
        sys.exit(__doc__)
    roteiros, voz, rotulo = sys.argv[1:4]
    ids = opt("--ids", "all")
    tomadas, modelo, estab = opt("--tomadas", "2"), opt("--modelo", "eleven_v4"), opt("--estabilidade", "0.3")
    minimo = float(opt("--minimo", "85"))
    d = json.load(open(roteiros, encoding="utf-8"))
    lista = [c["id"] for c in d["criativos"] if ids == "all" or c["id"] in ids.split(",")]
    resumo = []
    for cid in lista:
        pasta = RAIZ / "voz" / cid
        r = rodar(["uv", "run", "scripts/voz_dirigida.py", "bloco", cid, voz, rotulo, "--tomadas", tomadas,
                   "--modelo", modelo, "--estabilidade", estab, "--roteiros", roteiros])
        if r.returncode:
            print(f"{cid}: erro na geração\n{r.stderr[-600:]}")
            continue
        # palavras certas (voz_avaliar grava avaliacao.json na pasta)
        av = rodar(["uv", "run", "scripts/voz_avaliar.py", str(pasta.relative_to(RAIZ))])
        aval = {}
        if (pasta / "avaliacao.json").exists():
            for x in json.loads((pasta / "avaliacao.json").read_text()):
                aval[Path(x.get("arquivo", x.get("tomada", ""))).stem] = x
        cands = []
        for wav in sorted(pasta.glob(f"{rotulo}-*.wav")):
            if wav.stem.endswith(("-cta", ".palavras")):
                continue
            pj = pasta / "palavras" / f"{wav.stem}.json"
            if not pj.exists():
                rodar(["mlx_whisper", str(wav), "--model", "mlx-community/whisper-large-v3-turbo", "--language", "pt",
                       "--word-timestamps", "True", "--output-format", "json", "--output-dir", str(pasta / "palavras"),
                       "--output-name", wav.stem])
            rj = pasta / f"{wav.stem}.regua.json"
            rodar(["uv", "run", "--with", "numpy", "--with", "praat-parselmouth", "python", "scripts/voz_regua.py",
                   str(wav), str(pj), "--rotulo", wav.stem, "--saida", str(rj)])
            if not rj.exists():
                continue
            n, det = nota(json.loads(rj.read_text()).get("total", {}))
            pr = rodar(["uv", "run", "--with", "numpy", "--with", "praat-parselmouth", "python", "scripts/voz_pronuncia.py",
                        str(wav), str(pj)])
            pron = json.loads(pr.stdout.strip().splitlines()[-1]) if pr.stdout.strip() else {"falhas": ["sem medida"]}
            fiel = aval.get(wav.stem, {}).get("fiel", aval.get(wav.stem, {}).get("fidelidade"))
            dirigido = next(c for c in d["criativos"] if c["id"] == cid).get("falas_dirigidas", [])
            pl = pausas_de_lista(wav, pj, dirigido)
            if pl:  # itens colados: cada 10 ms abaixo de 180 ms na mediana tira 1 ponto (até 10)
                med = sorted(pl)[len(pl) // 2]
                n = round(n - min(10, max(0, (180 - med) / 10)), 1)
            cands.append({"tomada": wav.name, "nota": n, "pausas_lista_ms": pl, "fiel": fiel, "criterios": det, "pronuncia_ok": not pron["falhas"],
                          "pronuncia": pron,
                          "avaliar_nota": aval.get(wav.stem, {}).get("nota")})
        validas = [c for c in cands if (c["fiel"] is None or c["fiel"] >= 0.95) and c["pronuncia_ok"]]
        if not validas:
            (pasta / "escolha.json").write_text(json.dumps({"id": cid, "status": "refazer", "motivo":
                "nenhuma tomada com palavras e pronúncia certas", "candidatas": cands}, ensure_ascii=False, indent=1))
            resumo.append((cid, "-", 0, "refazer"))
            print(f"{cid:34s} nenhuma tomada válida (pronúncia ou palavras) refazer", flush=True)
            continue
        melhor = max(validas, key=lambda c: c["nota"])
        escolha = {"id": cid, "voz": voz, "modelo": modelo, "estabilidade": float(estab), "escolhida": melhor["tomada"],
                   "nota": melhor["nota"], "status": "ok" if melhor["nota"] >= minimo else "refazer", "candidatas": cands}
        (pasta / "escolha.json").write_text(json.dumps(escolha, ensure_ascii=False, indent=1))
        resumo.append((cid, melhor["tomada"], melhor["nota"], escolha["status"]))
        print(f"{cid:34s} {melhor['tomada']:16s} nota {melhor['nota']:5.1f} {escolha['status']}", flush=True)
    print(f"\n{sum(1 for x in resumo if x[3] == 'ok')}/{len(resumo)} com nota ≥ {minimo}")


if __name__ == "__main__":
    main()
