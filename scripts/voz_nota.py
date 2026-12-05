"""Nota de 0 a 100 de cada tomada contra a régua de entonação (capítulo 17), a partir dos *.regua.json.

Uso:
  python3 scripts/voz_nota.py voz/<id>/*.regua.json [--json saida.json]

Cada critério vale pontos e perde proporcionalmente à distância da faixa. Quanto maior a nota, mais perto do
locutor de anúncio medido. A nota escolhe entre tomadas que já passaram no filtro de palavras (voz_avaliar.py).
"""
import json, sys
from pathlib import Path

# (campo, mínimo, máximo, peso, tolerância: distância que zera o critério)
REGUA = [
    ("silabas_s", 4.6, 5.2, 20, 1.0),
    ("faixa_p5_p95_st", 13, 16, 12, 4),
    ("desvio_st", 4.0, 4.8, 8, 1.2),
    ("afirm_termina_baixo_pct", 100, 100, 20, 40),
    ("afirm_queda_no_fim_st", -12, -4, 8, 6),
    ("pausa_frase_mediana_s", 0.10, 0.35, 12, 0.25),
    ("pausa_virgula_mediana_s", 0.12, 0.25, 5, 0.15),
]
PESO_SOBE = 10      # cada afirmação com forma "sobe" tira isso
PESO_PAUSA_MAX = 5  # pausa entre frases acima de 0,6 s


# Acima do teto pesa a metade: voz expressiva demais (texto com perguntas, por exemplo) é menos grave que voz plana.
FOLGA_ACIMA = {"faixa_p5_p95_st": 2.0, "desvio_st": 2.0}


def criterio(v, lo, hi, tol, campo=""):
    if v is None:
        return 0.0
    if v > hi:
        tol = tol * FOLGA_ACIMA.get(campo, 1.0)
    d = lo - v if v < lo else v - hi if v > hi else 0.0
    return max(0.0, 1 - d / tol)


def nota(r):
    # critério sem medida (texto sem vírgula, sem afirmação) sai da conta em vez de zerar
    regua = [x for x in REGUA if r.get(x[0]) is not None]
    total = sum(p for *_, p, _ in regua) + PESO_PAUSA_MAX
    pts, det = 0.0, {}
    for campo, lo, hi, peso, tol in regua:
        k = criterio(r.get(campo), lo, hi, tol, campo)
        pts += k * peso
        det[campo] = round(k, 2)
    faixa = r.get("pausa_frase_faixa") or [0, 0]
    k = criterio(faixa[1], 0, 0.6, 0.6)
    pts += k * PESO_PAUSA_MAX
    det["pausa_frase_max"] = round(k, 2)
    sobe = (r.get("afirm_formas") or {}).get("sobe", 0)
    pts -= sobe * PESO_SOBE
    return round(max(0.0, 100 * pts / total), 1), det


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    saida = sys.argv[sys.argv.index("--json") + 1] if "--json" in sys.argv else None
    if saida in args:
        args.remove(saida)
    linhas = []
    for f in args:
        r = json.loads(Path(f).read_text())
        r = r.get("total", r)
        n, det = nota(r)
        linhas.append({"arquivo": f, "rotulo": r.get("rotulo", Path(f).stem), "nota": n, "criterios": det})
    linhas.sort(key=lambda x: -x["nota"])
    for x in linhas:
        fracos = [k for k, v in x["criterios"].items() if v < 1]
        print(f'{x["nota"]:5.1f}  {x["rotulo"]:34s} abaixo da régua: {", ".join(fracos) or "nada"}')
    if saida:
        Path(saida).write_text(json.dumps(linhas, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
