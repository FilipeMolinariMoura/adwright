# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy", "soundfile"]
# ///
"""Início AUDÍVEL de cada palavra do vo.json: o tempo em que a palavra começa a soar, para ancorar texto e efeitos na fala.

Uso:
    uv run scripts/inicios.py <pasta-do-filme> [--ver=palavra1,palavra2,...]

A pasta do filme precisa ter vo.json (palavras com t0 e t1) e audio/vo.wav. Sai assets/onsets.json (um tempo por
palavra, na ordem do vo.json) e assets/envelope.json (envelope da voz a 60 quadros por segundo).

Por que existe: procurar uma SUBIDA de energia depois do t0 falha em fala emendada ("o preço", "ele tirou"): a palavra não
tem subida própria e a regra pegava a plosiva do MEIO da palavra, atrasada em 100 a 160 ms. Aqui a regra olha o nível NO t0:

  1. Se no t0 a voz já está soando (nível a até 24 dB do pico da frase), a palavra emenda na anterior:
     o início é o t0 do vo.json, recuado até o vale de energia mais próximo nos 60 ms antes (a fronteira entre as
     palavras), nunca para frente.
  2. Se no t0 há silêncio (o vo.json às vezes põe a pausa dentro da palavra), o início é o primeiro quadro de 5 ms,
     até o t1, em que o nível chega a 30 dB do pico da frase (o começo audível, não o ápice da sílaba).
  3. Os inícios nunca andam para trás (anterior + 30 ms).
  4. Palavras-soco: o tempo vale o começo AUDÍVEL da sílaba TÔNICA, medido no espectro e gravado à mão em
     assets/inicios-conferidos.json ({"<índice>": [tempo, "palavra", "como foi medido"]}); esse arquivo manda sobre as regras de cima.

Com --ver, imprime o nível de 10 em 10 ms em volta das palavras pedidas, para conferir.
"""
import json, re, sys, unicodedata
from pathlib import Path
import numpy as np, soundfile as sf

args = [a for a in sys.argv[1:] if not a.startswith("--")]
ver = next((a.split("=", 1)[1] for a in sys.argv if a.startswith("--ver=")), "")
film = Path(args[0])
vo = json.loads((film / "vo.json").read_text(encoding="utf-8"))
x, sr = sf.read(film / "audio" / "vo.wav", always_2d=True); x = x.mean(axis=1)
hop = int(sr * 0.005); n = len(x) // hop
db = 20 * np.log10(np.sqrt(np.mean(x[: n * hop].reshape(n, hop) ** 2, axis=1) + 1e-12))
db = np.convolve(db, np.ones(2) / 2, mode="same")   # 10 ms
fr = lambda t: int(np.clip(round(t / 0.005), 0, n - 1))

# pico por frase (o vo.json marca o fim de frase com pontuação; sem isso, janela de 3 s)
words = vo["words"]
frase = []; k = 0
for w in words:
    frase.append(k)
    if re.search(r"[.!?]$", w["w"]): k += 1
picos = {}
for i, w in enumerate(words):
    picos.setdefault(frase[i], []).append(w)
pico = {f: db[fr(ws[0]["t0"]): fr(ws[-1]["t1"]) + 1].max() for f, ws in picos.items()}

out = []; ant = -1.0
for i, w in enumerate(words):
    P = pico[frase[i]]; a = fr(w["t0"]); b = max(fr(w["t1"]), a + 2)
    if db[a] >= P - 24:
        lo = fr(w["t0"] - 0.06)
        j = lo + int(np.argmin(db[lo: a + 1]))       # vale (fronteira) mais próximo antes
        t = j * 0.005 if db[j] < db[a] - 3 else w["t0"]
    else:
        idx = np.nonzero(db[a: b + 1] >= P - 30)[0]
        t = (a + idx[0]) * 0.005 if len(idx) else w["t0"]
    t = max(t, ant + 0.03); out.append(round(t, 3)); ant = t

# conferência manual (espectro: estouro, fricativa, formantes, f0): {"<índice>": [tempo, "palavra", "como foi medido"]}
conf = film / "assets" / "inicios-conferidos.json"
if conf.exists():
    for k, (t, w, _) in json.loads(conf.read_text(encoding="utf-8")).items():
        assert words[int(k)]["w"].strip(".,?!").lower() == w.lower(), (k, w, words[int(k)]["w"])
        out[int(k)] = t
(film / "assets").mkdir(exist_ok=True)
(film / "assets" / "onsets.json").write_text(json.dumps(out))
env = np.clip((db - db.max() + 60) / 60, 0, 1)
e60 = [round(float(env[fr(t)]), 3) for t in np.arange(0, n * 0.005, 1 / 60)]
(film / "assets" / "envelope.json").write_text(json.dumps({"rate": 60, "env": e60}))
d = [o - w["t0"] for o, w in zip(out, words)]
print(f"{film.name}: {len(out)} palavras, início audível - t0: mediana {np.median(d)*1000:+.0f} ms, faixa {min(d)*1000:+.0f} a {max(d)*1000:+.0f} ms")
norm = lambda s: re.sub(r"[^a-z0-9]", "", unicodedata.normalize("NFD", s).encode("ascii", "ignore").decode().lower())
for alvo in [v for v in ver.split(",") if v]:
    for i, w in enumerate(words):
        if norm(w["w"]) != norm(alvo): continue
        s = " ".join(f"{t:.2f}:{db[fr(t)]:.0f}" for t in np.arange(w["t0"] - 0.15, w["t0"] + 0.2, 0.01))
        print(f"[{w['w']} t0 {w['t0']:.2f} -> {out[i]:.3f}] {s}")
