"""Confere pela acústica a pronúncia de palavras que a voz sintética costuma errar (o Whisper não ajuda: escreve a palavra certa mesmo quando a fala sai errada).

Uso:
  uv run --with numpy --with praat-parselmouth python scripts/voz_pronuncia.py <tomada.wav> <palavras.json> [--json saida.json]

Hoje confere "IA" (dita "i-á", tônica no á): /i/ seguido de /a/ aberto com pelo menos 70 ms e tão forte quanto o /i/.
Sem isso a voz disse "ii", "iê" ou "Ía".
Sai com código 1 se alguma ocorrência falhar.
"""
import json, sys
import numpy as np, parselmouth


def checar_ia(snd, a, b):
    """"i-á" certo: /a/ aberto (F1 > 600 Hz, F2 < 1700 Hz) por pelo menos 70 ms e tão forte quanto o /i/ (até 1,5 dB
    abaixo): a tônica é o á. Calibrado em 03/12: as tomadas reprovadas de ouvido ("ii", "Ía") tinham 5 a 15 ms de /a/
    e 2,4 a 3,9 dB a menos que o /i/; as boas, 95 a 170 ms e diferença de -0,8 a +1,8 dB."""
    fm = snd.to_formant_burg(max_number_of_formants=5, maximum_formant=5000)
    it = snd.to_intensity(minimum_pitch=100)
    tt = np.arange(max(0, a - 0.02), min(snd.xmax, b + 0.08), 0.005)
    f1 = np.array([fm.get_value_at_time(1, t) for t in tt]); f2 = np.array([fm.get_value_at_time(2, t) for t in tt])
    db = np.array([it.get_value(t) for t in tt])
    ii = (f1 < 420) & (f2 > 1800); aa = (f1 > 600) & (f2 < 1700)
    dur_a = int(aa.sum() * 5)
    di = float(np.nanmax(db[ii])) if ii.any() else float("nan")
    da = float(np.nanmax(db[aa])) if aa.any() else float("nan")
    ok = bool(ii.any() and dur_a >= 70 and da >= di - 1.5)
    return ok, {"dur_a_ms": dur_a, "db_i": di if di == di else 0, "db_a": da if da == da else 0}


def main():
    wav, pj = sys.argv[1], sys.argv[2]
    snd = parselmouth.Sound(wav)
    w = [x for s in json.load(open(pj))["segments"] for x in s["words"]]
    res = []
    lim = [x["word"].strip().strip(".,;:?!").lower() for x in w]
    i = 0
    while i < len(w):
        a = b = None
        if lim[i] in ("ia", "i-á", "iá", "i-a"):
            a, b = w[i]["start"], w[i]["end"]
        elif i + 1 < len(w) and lim[i] in ("i", "í") and lim[i + 1] in ("a", "á", "há"):
            a, b = w[i]["start"], w[i + 1]["end"]; i += 1
        elif i + 1 < len(w) and lim[i] in ("aí", "ai") and lim[i + 1] in ("há", "a", "á"):
            # "a IA" transcrito "aí há": o /i/ está no fim do "aí"
            a, b = w[i]["start"] + 0.4 * (w[i]["end"] - w[i]["start"]), w[i + 1]["end"]; i += 1
        if a is not None:
            ok, m = checar_ia(snd, a, b)
            res.append({"palavra": "IA", "t": round(a, 2), "ok": ok, **{k: round(v) for k, v in m.items()}})
        i += 1
    falhas = [r for r in res if not r["ok"]]
    print(json.dumps({"ocorrencias": len(res), "falhas": falhas}, ensure_ascii=False))
    if "--json" in sys.argv:
        open(sys.argv[sys.argv.index("--json") + 1], "w").write(json.dumps(res, ensure_ascii=False, indent=1))
    sys.exit(1 if falhas else 0)


if __name__ == "__main__":
    main()
