# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy", "soundfile", "scipy"]
# ///
"""Abaixa os efeitos sonoros onde a voz fala, para a narração nunca ficar encoberta.

Dentro de cada palavra (do início audível ao fim audível) o efeito fica pelo menos --margem dB abaixo do nível da
palavra (RMS da voz + 2 dB, como na mixagem), na banda inteira e na faixa da fala (1 a 4 kHz). Fora das palavras
(vãos, antes da fala, depois do CTA) o efeito não é tocado: o whoosh e o golpe continuam inteiros nos vãos e só
cedem onde cairiam em cima de uma sílaba. O ganho desce em rampa de 8 ms, só o que falta, sem nunca subir.

Uso (da raiz do plugin ou do repositório):

    uv run scripts/efeitos_sob_a_voz.py <pasta-do-filme> [--margem 14.5]

Pelo comando da fábrica, como passo opcional entre os efeitos e a mixagem:

    node fabrica.mjs audio <pasta-do-filme> --efeitos-sob-a-voz

Arquivos que lê, dentro da pasta do filme:
    vo.json              palavras da narração (lista "words")
    assets/onsets.json   início audível de cada palavra, em segundos (veja scripts/inicios.py)
    assets/fins.json     (opcional) fim audível de cada palavra, em segundos; sem ele vale o t1 do vo.json
    audio/vo.wav         narração
    audio/sfx.wav        efeitos (saída do node fabrica.mjs audio, etapa de efeitos)

Escreve: audio/sfx.wav já abaixado; o original fica em audio/sfx.bruto.wav (refeito a cada rodada de áudio).
Sai com código 1 e uma frase em português se faltar algum arquivo.
"""
import argparse, json, shutil
from pathlib import Path
import numpy as np, soundfile as sf
from scipy import signal
from scipy.ndimage import minimum_filter1d, uniform_filter1d

ap = argparse.ArgumentParser(description="Abaixa os efeitos sonoros sob a voz (margem em dB dentro de cada palavra).",
                             epilog="Lê vo.json, assets/onsets.json, audio/vo.wav e audio/sfx.wav da pasta do filme.")
ap.add_argument("film", help="pasta do filme (a que tem vo.json e audio/)")
ap.add_argument("--margem", type=float, default=14.5, help="dB abaixo da palavra dentro dela (padrão 14,5)")
a = ap.parse_args()
F = Path(a.film)
faltam = [p for p in ("vo.json", "assets/onsets.json", "audio/vo.wav", "audio/sfx.wav") if not (F / p).exists()]
if faltam:
    raise SystemExit(f"efeitos_sob_a_voz: faltou em {F}: {', '.join(faltam)}. Rode antes o áudio (node fabrica.mjs audio {F}) e scripts/inicios.py.")
W = json.loads((F / "vo.json").read_text())["words"]
on = json.loads((F / "assets" / "onsets.json").read_text()); fins = F / "assets" / "fins.json"
fim = json.loads(fins.read_text()) if fins.exists() else [w["t1"] for w in W]
v, sr = sf.read(F / "audio" / "vo.wav", always_2d=True); x0, _ = sf.read(F / "audio" / "sfx.wav", always_2d=True)
shutil.copyfile(F / "audio" / "sfx.wav", F / "audio" / "sfx.bruto.wav")
v = v.mean(1) * 10 ** (2 / 20)
bp = signal.butter(4, [1000 / (sr / 2), 4000 / (sr / 2)], "band", output="sos")
H = int(0.02 * sr); S = H // 2
db = lambda s: 20 * np.log10(np.sqrt(np.mean(s ** 2)) + 1e-9)
n = min(len(v), len(x0)); v = v[:n]
vb = signal.sosfiltfilt(bp, v)
x = x0[:n].copy()
for _ in range(4):
    mono = x.mean(1); xb = signal.sosfiltfilt(bp, mono)
    red = np.zeros(n // S + 2)          # dB a descer, por passo de 10 ms (centro do quadro de 20 ms)
    for i in range(len(W)):
        k0, k1 = int(on[i] * sr), max(int(on[i] * sr) + H, int(fim[i] * sr))
        vf, vbn = db(v[k0:k1]), db(vb[k0:k1])
        for k in range(k0, min(k1, n) - H + 1, S):
            xf, xbn = db(mono[k:k + H]), db(xb[k:k + H])
            r = 0.0
            if xf > -60: r = max(r, xf - (vf - a.margem))
            if xf > -60 and xbn > -70: r = max(r, xbn - (vbn - a.margem))
            red[(k + H // 2) // S] = max(red[(k + H // 2) // S], r)
    if red.max() <= 0: break
    # o quadro de 20 ms mede o que cai dentro dele: a descida vale de ±1 quadro; rampa de 8 ms
    red = -red
    g_db = np.interp(np.arange(n) / sr, (np.arange(len(red)) * S) / sr, red)
    w = int(0.03 * sr)
    g_db = minimum_filter1d(g_db, w)                                  # alarga a descida (o mínimo é a maior redução)
    g_db = uniform_filter1d(g_db, int(0.008 * sr))                    # rampa de 8 ms
    g_db = np.minimum(g_db, 0)
    x = x * (10 ** (g_db / 20))[:, None]
    # a próxima volta mede o resultado e só desce o que ainda faltar
y = np.zeros_like(x0); y[:n] = x; y[n:] = x0[n:]
sf.write(F / "audio" / "sfx.wav", y, sr, subtype="FLOAT")
print(f"efeitos_sob_a_voz: margem {a.margem} dB nas palavras (original em audio/sfx.bruto.wav)")
