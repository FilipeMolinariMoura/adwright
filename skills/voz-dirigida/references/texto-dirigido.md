# Texto dirigido

Extrato de `docs/12-voz-dirigida.md` §12.3 e `scripts/voz_dirigir.py`. Só o `eleven_v3` e o `eleven_v4` obedecem às marcações; o `eleven_multilingual_v2` as ignora e responde à pontuação.

## Ferramentas de direção

1. **Marcações de tom** entre colchetes; uma vale até a próxima. Uma por ideia: com uma por frase a leitura fica teatral e instável.
2. **Ênfase em CAIXA ALTA**, uma palavra por frase, na primeira palavra de conteúdo.
3. **Reticências** abrem pausa antes da palavra que importa.

| Marcação | Efeito |
|---|---|
| `[serious]` | peso, sem sorriso (abertura) |
| `[dramatic]` | a virada |
| `[short pause]` | deixa a frase assentar; entre itens de lista |
| `[warmly]` | aproxima (explicação do produto) |
| `[curious]` | final subindo de verdade (pergunta de sim ou não) |
| `[confident]` | resposta seca |
| `[excited]` | energia |
| `[amazed]` | surpresa |

## Regras do `voz_dirigir.py`

- `[serious]` na abertura; uma ênfase por frase;
- lista em staccato (3 ou mais frases curtas seguidas): `[short pause]` entre todos os itens, sem `[rushed]`;
- `[short pause]` antes da pergunta-ponte, antes da resposta a ela e antes do CTA;
- pontuação final preservada; nada de "!" no staccato;
- grafia de pronúncia da tabela `PRONUNCIA` ("IA" vira "i-á").

## Dois textos, sempre

O roteiro aprovado (`falas`) fica limpo. O texto dirigido é `falas_dirigidas`, com as mesmas palavras na mesma ordem. O filtro e o `vo_montar.py` conferem contra o texto limpo (`voz/<id>/texto.txt`).

## Presets das amostras (`voz_dirigida.py amostras --presets`)

| Preset | Modelo | Ajuste | Texto |
|---|---|---|---|
| `v3-natural` | eleven_v3 | estabilidade 0,5 | limpo |
| `v3-estavel` | eleven_v3 | estabilidade 1,0 | limpo |
| `v3-dirigida` | eleven_v3 | estabilidade 0,5 | dirigido |
| `v3-criativa` | eleven_v3 | estabilidade 0,0 | dirigido |
| `v2` | eleven_multilingual_v2 | stability 0,30, style 0,55 | limpo |
| `v4-limpa` | eleven_v4 | estabilidade 0,5 | limpo |
| `v4-dirigida` | eleven_v4 | estabilidade 0,5 | dirigido |
| `v4-solta` | eleven_v4 | estabilidade 0,3 | dirigido |

## Exemplo

```
[serious] Você ABRIU mais cedo. Mas a FILA continua igual. [short pause]
Enquanto você põe mais gente no balcão, a padaria da esquina TIROU gente do balcão.
E COMO ela resolveu? [short pause] Pôs um forno novo, com timer, no meio da cozinha.
[short pause] MISTURA. [short pause] ASSA. [short pause] EMBALA. [short pause] ENTREGA.
```

## Motores gratuitos

Mesmo processo, direção só por pontuação: reticências, dois-pontos, perguntas, frases curtas. Kokoro roda local (`voz_kokoro.py`, vozes `pf_dora`, `pm_alex`, `pm_santa`); Fish Audio funciona melhor frase a frase (`voz_por_frase.py --motor fish`) e pede grafia fonética em estrangeirismos.
