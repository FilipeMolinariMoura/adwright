"""Escreve o texto dirigido (falas_dirigidas) de cada criativo a partir das falas limpas, com as regras do capítulo 17.

Uso:
  python3 scripts/voz_dirigir.py <roteiros.json> [--ids a,b] [--sobrescrever] [--mostrar]

Regras (para Eleven v3/v4):
  - [serious] na abertura;
  - uma ênfase por frase, em CAIXA ALTA, na primeira palavra de conteúdo;
  - lista em staccato (3 ou mais frases curtas seguidas, ou 3 ou mais frases de até 5 palavras que começam com a
    mesma palavra, como "Sem X. Sem Y. Sem Z."): [short pause] entre TODOS os itens, sem [rushed]. Medido em 03/12:
    com [rushed] os itens saem colados (40 a 180 ms); com [short pause] entre eles, 170 a 350 ms (ref: 250 a 360);
  - [short pause] antes da pergunta-ponte ("E o que ele fez?"), antes da resposta a ela e antes do CTA;
  - pontuação final preservada; nada de "!" no staccato;
  - grafia de pronúncia (PRONUNCIA): "IA" vai como "i-á", porque escrito "IA" a voz às vezes diz "ii" ou "iê"
    (medido em 03/12; confira com voz_pronuncia.py). A tela continua com "IA".
Quem já tem falas_dirigidas escritas à mão é preservado, a não ser com --sobrescrever.
"""
import json, re, sys

PARADA = set("""você voce o a os as e mas seu sua seus suas um uma de do da dos das no na nos nas pra pro para que se em com
ele ela eles elas isso essa esse este esta eu te me nem já ja só so quem ao aos à às por não nao é tá ta tem foi
cada todo toda ou mais menos também tambem enquanto quando como qual onde aqui ali lá la hoje depois antes até ate
sem sobre entre ainda olha imagina tinha tava estava era vai vou ser está fica ficou continua dá da sabe""".split())
PRONUNCIA = [(re.compile(r"\bIA\b"), "i-á")]
CURTA = 3  # palavras: frase curta de staccato
FRASE = re.compile(r"[^.?!]+[.?!]+|[^.?!]+$")


def frases(texto):
    return [f.strip() for f in FRASE.findall(texto) if f.strip()]


def enfatizar(f):
    tokens = f.split(" ")
    for i, t in enumerate(tokens):
        nu = re.sub(r"[^\wÀ-ú]", "", t)
        if not nu or nu.lower() in PARADA or nu.isdigit():
            continue
        if nu.isupper() and len(nu) <= 3:  # sigla (IA): já é ênfase
            return f
        tokens[i] = t.replace(nu, nu.upper())
        return " ".join(tokens)
    return f


def ponte(f):
    """A pergunta-ponte ("E o que ele fez?"): pausa antes e depois. As outras perguntas saem corridas."""
    return f.endswith("?") and bool(re.match(r"^(e |mas )?(o que|e agora|e quem|sabe o que|a diferença|qual foi|no lugar|o seu concorrente|e o seu)", f.lower()))


def dirigir(falas):
    fr = [f for x in falas for f in frases(x)]
    n = len(fr)
    curta = [len(f.split()) <= CURTA and not f.endswith("?") and "saiba mais" not in f.lower() for f in fr]
    saida = []
    i = 0
    while i < n:
        f = fr[i]
        # sequência de staccato
        j = i
        while j < n and curta[j]:
            j += 1
        lista = j - i >= 3 and any(len(x.split()) == 1 for x in fr[i:j])
        if lista:
            if j < n and fr[j].lower().startswith("e ") and not fr[j].endswith("?"):
                j += 1  # o fecho da lista ("E vende.", "E manda o link.") é o último item
        else:
            # anáfora: "Sem X. Sem Y. Sem Z." / "Menos X. Mais Y."
            j = i
            prim = f.split()[0].lower() if f.split() else ""
            while j < n and fr[j].split() and fr[j].split()[0].lower() == prim and len(fr[j].split()) <= 5 \
                    and not fr[j].endswith("?"):
                j += 1
            lista = j - i >= 3
        if lista:
            itens = [enfatizar(x) for x in fr[i:j]]
            pre = "[serious] " if i == 0 else ""
            saida.append(pre + " [short pause] ".join(itens))
            i = j
            continue
        pre = ""
        if i == 0:
            pre = "[serious] "
        elif ponte(f):
            pre = "[short pause] "
        elif "saiba mais" in f.lower() or (i > 0 and ponte(fr[i - 1])):
            pre = "[short pause] "
        saida.append(pre + (f if "saiba mais" in f.lower() else enfatizar(f)))
        i += 1
    return [pronunciar(x) for x in saida]


def pronunciar(t):
    for rx, grafia in PRONUNCIA:
        t = rx.sub(grafia, t)
    return t


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    arq = sys.argv[1]
    ids = sys.argv[sys.argv.index("--ids") + 1].split(",") if "--ids" in sys.argv else None
    d = json.load(open(arq, encoding="utf-8"))
    feitos = 0
    for c in d["criativos"]:
        if ids and c["id"] not in ids:
            continue
        if c.get("falas_dirigidas") and "--sobrescrever" not in sys.argv:
            continue
        if c.get("direcao_manual") and "--forcar-manual" not in sys.argv:
            continue  # direção escrita à mão: só com --forcar-manual
        falas = [d.get("cta_fala", "") if f == "CTA" else f for f in c["falas"]]
        c["falas_dirigidas"] = dirigir(falas)
        feitos += 1
        if "--mostrar" in sys.argv:
            print(f'\n{c["id"]}\n  ' + "\n  ".join(c["falas_dirigidas"]))
    json.dump(d, open(arq, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print(f"\n{feitos} criativos dirigidos em {arq}")


if __name__ == "__main__":
    main()
