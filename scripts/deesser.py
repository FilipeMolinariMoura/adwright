# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy", "soundfile", "scipy"]
# ///
"""De-esser da voz: baixa os /s/ que chegam ao nível das vogais na banda de 5 a 11 kHz.

Uso:
    uv run scripts/deesser.py <pasta-do-filme> [--db 4.5]

Lê audio/vo.bruto.wav (na primeira vez, copia o audio/vo.wav que o vo_montar.py gravou) e grava audio/vo.wav.
Só a banda acima de 5 kHz desce, e só nos quadros em que ela chega perto do nível da voz inteira (sibilante):
redução = --db x (quanto a banda alta passa de "voz - 7 dB", em 4 dB de rampa), ataque 2 ms, soltura 40 ms.
A divisão em bandas é de fase zero (alta = filtfilt; baixa = sinal - alta), então fora dos /s/ o sinal sai idêntico
e a voz não muda de lugar no tempo (os inícios em assets/onsets.json continuam valendo). Rode de novo à vontade:
parte sempre do vo.bruto.wav.
"""
import shutil, sys
from pathlib import Path
import numpy as np, soundfile as sf
from scipy import signal

F = Path(sys.argv[1]); DB = float(sys.argv[sys.argv.index("--db") + 1]) if "--db" in sys.argv else 4.5
bruto, vo = F / "audio" / "vo.bruto.wav", F / "audio" / "vo.wav"
if not bruto.exists(): shutil.copy(vo, bruto)
x, sr = sf.read(bruto, always_2d=True)
sos = signal.butter(4, 5000, "hp", fs=sr, output="sos")
alta = signal.sosfiltfilt(sos, x, axis=0); baixa = x - alta
m = lambda y: y.mean(axis=1)
def nivel(y, ms=5):
    k = int(sr * ms / 1000); e = np.convolve(m(y) ** 2, np.ones(k) / k, mode="same")
    return 10 * np.log10(e + 1e-12)
red = DB * np.clip((nivel(alta) - (nivel(x) - 7)) / 4, 0, 1)
# balística: ataque 2 ms, soltura 40 ms
aA, aR = np.exp(-1 / (sr * 0.002)), np.exp(-1 / (sr * 0.040)); r = np.zeros_like(red); v = 0.0
for i, d in enumerate(red):
    v = aA * v + (1 - aA) * d if d > v else aR * v + (1 - aR) * d
    r[i] = v
y = baixa + alta * (10 ** (-r / 20))[:, None]
sf.write(vo, y, sr, subtype="PCM_24")
ativo = r > 1.0
print(f"de-esser: {ativo.mean() * 100:.1f}% do tempo com redução > 1 dB, máximo {r.max():.1f} dB -> {vo}")
