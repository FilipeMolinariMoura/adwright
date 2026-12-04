"""Confere se os roteiros repetem texto das referências (engenharia reversa: estrutura pode, frase não).

Uso:
  python3 scripts/conferir_copia.py <roteiros.json> <transcricao.json ou .txt> [...] [--n 4]

Mostra cada fala com N ou mais palavras seguidas iguais a alguma referência (padrão 4, sem acento e pontuação).
Julgue cada uma: estrutura genérica ("o vizinho abriu uma", verbos do produto) pode ficar; frase de efeito,
gancho, bordão e sequência da referência não. Rode antes de gerar a voz: texto trocado depois custa voz e filme.
Sai com código 1 se houver alguma ocorrência.
"""
import json, re, sys, unicodedata
from pathlib import Path


def norm(s):
    s = unicodedata.normalize("NFD", s.lower())
    return re.findall(r"[a-z0-9]+", "".join(c for c in s if unicodedata.category(c) != "Mn"))


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    n = int(sys.argv[sys.argv.index("--n") + 1]) if "--n" in sys.argv else 4
    if "--n" in sys.argv:
        args.remove(str(n))
    if len(args) < 2:
        sys.exit(__doc__)
    rot, refs = args[0], args[1:]
    grams = {}
    for r in refs:
        txt = Path(r).read_text(encoding="utf-8")
        t = norm(json.loads(txt)["text"] if r.endswith(".json") else txt)
        for i in range(len(t) - n + 1):
            grams.setdefault(" ".join(t[i:i + n]), set()).add(Path(r).stem)
    total = 0
    for c in json.load(open(rot, encoding="utf-8"))["criativos"]:
        for f in c["falas"]:
            w = norm(f)
            hit = {g for g in (" ".join(w[i:i + n]) for i in range(len(w) - n + 1)) if g in grams}
            if hit:
                total += 1
                print(f'{c["id"]:34s} {sorted({r for g in hit for r in grams[g]})} {f}\n{"":34s} trechos: {sorted(hit)}')
    print(f"\n{total} falas com {n}+ palavras seguidas de uma referência")
    sys.exit(1 if total else 0)


if __name__ == "__main__":
    main()
