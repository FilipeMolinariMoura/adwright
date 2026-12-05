"""Mede o mix de um filme contra a voz.

Uso:
  python3 medir_vaos.py <pasta-do-filme> [--passa-alta 300] [--efeitos 2.4,9.1,...]

Precisa de <filme>/vo.json, audio/vo.wav, audio/mix.wav (e audio/sfx.wav com --efeitos). Só usa ffmpeg.

1. Vãos: nível médio do mix nos silêncios entre frases (>= 0,15 s), contra o nível médio da voz nas frases.
   Meta: de 10 a 15 dB abaixo. Com --passa-alta 300 só conta a energia acima de 300 Hz (o que o celular reproduz).
   O mix inclui efeitos: vão com efeito lê mais alto; julgue sem ele.
2. Efeitos (--efeitos, instantes em segundos): pico de cada efeito em sfx.wav contra o nível médio da voz.
   Meta: no máximo 12 dB abaixo da voz. Mostra também a palavra falada no instante do efeito.
"""
import json, re, subprocess, sys
from pathlib import Path


def arg(nome, padrao=None):
    return sys.argv[sys.argv.index(nome) + 1] if nome in sys.argv else padrao


def nivel(arq, t0, t1, filtro="", campo="mean_volume"):
    af = (filtro + "," if filtro else "") + "volumedetect"
    r = subprocess.run(["ffmpeg", "-hide_banner", "-ss", f"{t0:.3f}", "-to", f"{t1:.3f}", "-i", str(arq), "-af", af, "-f", "null", "-"],
                       capture_output=True, text=True)
    m = re.search(campo + r": (-?[\d.]+) dB", r.stderr)
    return float(m.group(1)) if m else None


def main():
    if len(sys.argv) < 2 or sys.argv[1].startswith("--"):
        sys.exit(__doc__)
    film = Path(sys.argv[1])
    vo = json.loads((film / "vo.json").read_text(encoding="utf-8"))
    frases = vo["frases"]
    voz = [v for v in (nivel(film / "audio" / "vo.wav", f["t0"], f["t1"]) for f in frases) if v is not None]
    mv = sum(voz) / len(voz)
    print(f"voz: {mv:.1f} dB (média de {len(voz)} frases; maior diferença entre frases {max(voz) - min(voz):.1f} dB)")
    hp = arg("--passa-alta")
    filtro = f"highpass=f={hp}" if hp else ""
    for i, (a, b) in enumerate(zip(frases, frases[1:]), 1):
        if b["t0"] - a["t1"] >= 0.15:
            v = nivel(film / "audio" / "mix.wav", a["t1"] + 0.03, b["t0"] - 0.03, filtro)
            if v is not None:
                print(f"vão {i} ({a['t1']:.2f}-{b['t0']:.2f} s): {mv - v:.1f} dB abaixo da voz  {'OK' if 10 <= mv - v <= 15 else 'FORA de 10 a 15'}")
    ef = arg("--efeitos")
    if ef:
        palavras = vo["words"]
        for t in (float(x) for x in ef.split(",")):
            pico = nivel(film / "audio" / "sfx.wav", max(0, t - 0.05), t + 0.4, campo="max_volume")
            sob = next((w["w"] for w in palavras if w["t0"] <= t <= w["t1"]), "-")
            if pico is not None:
                d = mv - pico
                print(f"efeito {t:.2f} s: pico {d:.1f} dB abaixo da voz  {'OK' if d <= 12 else 'FRACO (> 12)'}  palavra sob o efeito: {sob}")


if __name__ == "__main__":
    main()
