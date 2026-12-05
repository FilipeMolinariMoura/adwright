# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy", "pillow"]
# ///
"""Engenharia reversa de um anúncio em vídeo: desmonta a referência em números.

Uso:
  uv run scripts/engenharia_reversa.py <video.mp4> [<outro.mp4> ...] --saida <pasta> [--limiar 8] [--fps-folha 2]

Para cada vídeo grava em <pasta>/<nome>/:
  folha.jpg          folha de contato com o tempo em cada quadro (fps-folha quadros por segundo)
  trocas/NNN_T.jpg   um quadro logo depois de cada troca de imagem detectada
  audio.wav          áudio mono 16 kHz
  fala.json          transcrição com o tempo de cada palavra (mlx_whisper ou whisper-cli, se houver)
  voz.wav, trilha.wav separação com o demucs (se houver)
  dados.json         todas as medidas
  relatorio.md       a ficha com os números e o esqueleto da decupagem para preencher olhando os quadros

O que a ferramenta mede sozinha: duração, resolução, fps, trocas de imagem (scdet do ffmpeg), duração média
dos planos, tempo até a primeira palavra, palavras por minuto, pausas entre frases, paleta dominante.
O que ela NÃO faz: dizer por que funciona. Isso é a leitura dos quadros (capítulo 15).
"""
import argparse, json, os, re, shutil, subprocess, sys
from pathlib import Path

import numpy as np
from PIL import Image

FONTE = next((p for p in ["/System/Library/Fonts/Helvetica.ttc", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
                           "C:/Windows/Fonts/arial.ttf"] if os.path.exists(p)), None)


def sh(cmd, **kw):
    return subprocess.run(cmd, capture_output=True, text=True, **kw)


def tem(bin_):
    return shutil.which(bin_) is not None


def sondar(v):
    r = sh(["ffprobe", "-v", "error", "-show_entries", "format=duration:stream=codec_type,width,height,r_frame_rate",
            "-of", "json", str(v)])
    d = json.loads(r.stdout)
    vid = next(s for s in d["streams"] if s["codec_type"] == "video")
    n, den = (int(x) for x in vid["r_frame_rate"].split("/"))
    return {"duracao": float(d["format"]["duration"]), "largura": vid["width"], "altura": vid["height"],
            "fps": round(n / den, 3), "tem_audio": any(s["codec_type"] == "audio" for s in d["streams"])}


def trocas(v, limiar):
    """Trocas de imagem pelo scdet. Eventos a menos de 0,12 s um do outro viram um só (transição com vários quadros)."""
    r = sh(["ffmpeg", "-hide_banner", "-i", str(v), "-vf", f"scdet=threshold={limiar}", "-an", "-f", "null", "-"])
    ts = [float(x) for x in re.findall(r"lavfi\.scd\.time: ([0-9.]+)", r.stderr)]
    eventos = []
    for t in ts:
        if eventos and t - eventos[-1][-1] < 0.12:
            eventos[-1].append(t)
        else:
            eventos.append([t])
    return [{"t": round(e[0], 3), "fim": round(e[-1], 3), "quadros": len(e)} for e in eventos]


def folha(v, pasta, fps):
    q = pasta / "_q"; q.mkdir(exist_ok=True)
    rot = f"drawtext=fontfile='{FONTE}':text='%{{pts\\:hms}}':x=6:y=6:fontsize=20:fontcolor=yellow:box=1:boxcolor=black@0.6" if FONTE else "null"
    sh(["ffmpeg", "-v", "error", "-y", "-i", str(v), "-vf", f"fps={fps},scale=270:-2,{rot}", str(q / "%04d.jpg")])
    n = len(list(q.glob("*.jpg")))
    cols = 8
    sh(["ffmpeg", "-v", "error", "-y", "-i", str(q / "%04d.jpg"), "-vf", f"tile={cols}x{(n + cols - 1) // cols}",
        "-frames:v", "1", "-q:v", "3", str(pasta / "folha.jpg")])
    return q, n


def quadros_de_troca(v, pasta, evs):
    d = pasta / "trocas"; d.mkdir(exist_ok=True)
    for i, e in enumerate(evs):
        t = e["fim"] + 0.1
        sh(["ffmpeg", "-v", "error", "-y", "-ss", f"{t:.3f}", "-i", str(v), "-frames:v", "1", "-vf", "scale=360:-2",
            str(d / f"{i:03d}_{t:06.2f}.jpg")])


def transcrever(wav, pasta, lingua):
    if tem("mlx_whisper"):
        sh(["mlx_whisper", str(wav), "--model", "mlx-community/whisper-large-v3-turbo", "--word-timestamps", "True",
            "--output-format", "json", "--output-dir", str(pasta), "--output-name", "fala"] + (["--language", lingua] if lingua else []))
    elif tem("whisper-cli"):
        modelo = os.environ.get("WHISPER_CPP_MODELO", "")
        if modelo:
            sh(["whisper-cli", "-m", modelo, "-f", str(wav), "-ojf", "-of", str(pasta / "fala")] + (["-l", lingua] if lingua else []))
    f = pasta / "fala.json"
    return json.loads(f.read_text()) if f.exists() else None


def medir_fala(fala):
    if not fala or "segments" not in fala:
        return {}
    pal = [w for s in fala["segments"] for w in s.get("words", [])]
    if not pal:
        return {}
    falado = sum(w["end"] - w["start"] for w in pal)
    pausas = [round(b["start"] - a["end"], 3) for a, b in zip(pal, pal[1:]) if b["start"] - a["end"] > 0.15]
    frases = [{"t0": round(s["start"], 2), "t1": round(s["end"], 2), "texto": s["text"].strip(),
               "palavras": len(s.get("words", []))} for s in fala["segments"]]
    total = pal[-1]["end"] - pal[0]["start"]
    return {"primeira_palavra_s": round(pal[0]["start"], 3), "palavras": len(pal),
            "palavras_por_minuto": round(len(pal) / total * 60, 1) if total else None,
            "palavras_por_minuto_sem_pausas": round(len(pal) / falado * 60, 1) if falado else None,
            "pausas_maiores_que_150ms": len(pausas), "pausa_media_s": round(float(np.mean(pausas)), 3) if pausas else 0,
            "pausa_max_s": max(pausas) if pausas else 0, "frases": frases}


def paleta(q, k=8):
    fotos = sorted(q.glob("*.jpg"))
    if not fotos:
        return []
    amostra = []
    for f in fotos[:: max(1, len(fotos) // 40)]:
        a = np.asarray(Image.open(f).convert("RGB").resize((60, 107)), dtype=np.float32).reshape(-1, 3)
        amostra.append(a[np.random.default_rng(0).choice(len(a), 400, replace=False)])
    x = np.concatenate(amostra)
    rng = np.random.default_rng(1)
    c = x[rng.choice(len(x), k, replace=False)]
    for _ in range(25):
        lab = np.argmin(((x[:, None] - c[None]) ** 2).sum(-1), 1)
        c = np.array([x[lab == i].mean(0) if (lab == i).any() else c[i] for i in range(k)])
    peso = np.bincount(lab, minlength=k) / len(x)
    ordem = np.argsort(-peso)
    return [{"hex": "#%02X%02X%02X" % tuple(int(v) for v in c[i]), "fracao": round(float(peso[i]), 3)} for i in ordem]


def separar(wav, pasta):
    if not tem("demucs"):
        return False
    tmp = pasta / "_demucs"
    sh(["demucs", "--two-stems", "vocals", "-o", str(tmp), str(wav)])
    achados = list(tmp.rglob("vocals.wav"))
    if achados:
        shutil.move(str(achados[0]), pasta / "voz.wav")
        resto = list(tmp.rglob("no_vocals.wav"))
        if resto:
            shutil.move(str(resto[0]), pasta / "trilha.wav")
    shutil.rmtree(tmp, ignore_errors=True)
    return (pasta / "voz.wav").exists()


def relatorio(nome, d):
    f = d["fala"]
    linhas = [f"# Engenharia reversa · {nome}", "",
              "## Ficha medida", "",
              "| Medida | Valor |", "|---|---|",
              f"| Duração | {d['video']['duracao']:.2f} s |",
              f"| Quadro | {d['video']['largura']}×{d['video']['altura']} a {d['video']['fps']} fps |",
              f"| Trocas de imagem | {len(d['trocas'])} (uma a cada {d['plano_medio_s']} s em média) |"]
    if f:
        linhas += [f"| Primeira palavra | {f['primeira_palavra_s']} s |",
                   f"| Ritmo da fala | {f['palavras_por_minuto']} palavras/min ({f['palavras_por_minuto_sem_pausas']} sem as pausas) |",
                   f"| Pausas acima de 150 ms | {f['pausas_maiores_que_150ms']}, média {f['pausa_media_s']} s, máxima {f['pausa_max_s']} s |"]
    linhas += ["", "**Paleta dominante:** " + ", ".join(f"`{p['hex']}` {p['fracao']:.0%}" for p in d["paleta"]), ""]
    if f:
        linhas += ["## Fala, frase a frase", "", "| t0 | t1 | Frase |", "|---|---|---|"]
        linhas += [f"| {s['t0']} | {s['t1']} | {s['texto']} |" for s in f["frases"]]
    linhas += ["", "## Decupagem (preencha olhando folha.jpg e trocas/)", "",
               "| # | t_in | t_out | Fala | Texto na tela | Fundo/cor | Elementos | Entrada/saída | Transição | Efeito sonoro |",
               "|---|---|---|---|---|---|---|---|---|---|"]
    bordas = [0.0] + [e["t"] for e in d["trocas"]] + [d["video"]["duracao"]]
    linhas += [f"| {i + 1} | {a:.2f} | {b:.2f} |  |  |  |  |  |  |  |" for i, (a, b) in enumerate(zip(bordas, bordas[1:]))]
    linhas += ["", "## Leitura (o porquê)", "", "- Estrutura retórica:", "- Vocabulário de movimento (nome, ms, easing, desfoque, escala):",
               "- O que é 3D e o que é 2D:", "- Voz: gênero, energia, onde cai a ênfase, como termina cada frase:",
               "- Trilha e efeitos: estilo, BPM, onde batem:", "- O que é marca deles (não copiar) e o que é linguagem do gênero (pode):", ""]
    return "\n".join(linhas)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("videos", nargs="+")
    ap.add_argument("--saida", required=True)
    ap.add_argument("--limiar", type=float, default=8, help="sensibilidade do scdet (menor = mais trocas)")
    ap.add_argument("--fps-folha", type=float, default=2)
    ap.add_argument("--lingua", default="pt")
    ap.add_argument("--sem-separar", action="store_true")
    a = ap.parse_args()
    for b in ("ffmpeg", "ffprobe"):
        if not tem(b):
            sys.exit(f"falta o {b} no PATH")
    for v in map(Path, a.videos):
        nome = re.sub(r"[^a-zA-Z0-9_-]+", "-", v.stem).strip("-").lower()
        pasta = Path(a.saida) / nome
        pasta.mkdir(parents=True, exist_ok=True)
        print(f"· {v.name} -> {pasta}")
        info = sondar(v)
        evs = trocas(v, a.limiar)
        q, _ = folha(v, pasta, a.fps_folha)
        quadros_de_troca(v, pasta, evs)
        fala = None
        if info["tem_audio"]:
            wav = pasta / "audio.wav"
            sh(["ffmpeg", "-v", "error", "-y", "-i", str(v), "-ar", "16000", "-ac", "1", str(wav)])
            fala = transcrever(wav, pasta, a.lingua)
            if not a.sem_separar:
                separar(wav, pasta)
        bordas = [0.0] + [e["t"] for e in evs] + [info["duracao"]]
        d = {"video": info, "trocas": evs,
             "plano_medio_s": round(float(np.mean(np.diff(bordas))), 2),
             "fala": medir_fala(fala), "paleta": paleta(q)}
        shutil.rmtree(q, ignore_errors=True)
        (pasta / "dados.json").write_text(json.dumps(d, ensure_ascii=False, indent=1))
        (pasta / "relatorio.md").write_text(relatorio(v.name, d))
        f = d["fala"]
        print(f"  {info['duracao']:.1f} s · {len(evs)} trocas · plano médio {d['plano_medio_s']} s"
              + (f" · {f['palavras_por_minuto']} ppm · 1ª palavra {f['primeira_palavra_s']} s" if f else ""))


if __name__ == "__main__":
    main()
