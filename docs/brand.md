# Marca Adwright

## Nome e significado
**Adwright** = *ad* (anúncio) + *wright* (quem fabrica, como em *playwright* e *shipwright*). Quem faz anúncio com as próprias mãos. Subtítulo: **a fábrica de criativos com IA**. Tagline em inglês: *From one sentence to a finished video ad.*

## O símbolo
Um **A** firme com uma **barra de claquete** aberta em cima. O A é a peça; a claquete diz que o produto é vídeo. A barra é a única parte em amarelo e é feita de tiras separadas por vãos, então o símbolo funciona em 1 cor e continua legível em 16 px. Arquivos em `assets/brand/`:

| Arquivo | Uso |
|---|---|
| `icon.svg`, `icon-512.png`, `icon-256.png`, `favicon-32.png` | avatar, app, favicon |
| `icon-mono.svg`, `icon-mono-white.svg` | 1 cor (carimbo, impressão, fundo colorido) |
| `logo.svg` | símbolo + nome; troca sozinho entre claro e escuro (README) |
| `logo-light.svg` / `logo-dark.svg` | para fundo claro / fundo escuro |
| `wordmark*.svg` | só o nome |
| `social-preview.png` (1280×640), `readme-banner.png` (1600×400) | GitHub e README |

## Tom de voz (para leigos)
- Fale como quem explica ao dono do negócio, em português comum: "peça o anúncio e receba o vídeo pronto".
- Frases curtas, verbo no começo, sem jargão. Se um termo técnico for inevitável, explique na mesma frase.
- Prometa o que a pessoa vê (um vídeo pronto), não a tecnologia por trás.
- Sem exagero ("revolucionário", "mágico") e sem tecnês ("pipeline", "render", "prompt") na frente do usuário.

## Cores
| Papel | Cor | Observação |
|---|---|---|
| Marca | `#5B3DF5` (alta `#7A5CFF`, baixa `#3F22D6`) | violeta; fundo do símbolo |
| Acento | `#FFB224` | só para a claquete e destaques pequenos |
| Ink | `#0A0A12` | fundo escuro e texto |
| Neutros | 950 `#0A0A12` até 0 `#FFFFFF` | 12 degraus em `tokens.json` |

Contrastes conferidos (WCAG, razão): branco sobre marca **6,12** (AA); branco sobre ink **19,72**; acento sobre ink **10,93**; ink sobre acento **10,93**; neutro 300 sobre ink **12,03**; neutro 600 sobre branco **8,63**; marca sobre branco **6,12**; marca clara `#7A5CFF` sobre ink **4,51** (AA). A marca `#5B3DF5` sobre ink dá só 3,22: use apenas em gráfico ou texto grande, nunca em texto corrido. Lista completa em `tokens.json`. Tokens: `tokens.json` e `tokens.css` (variáveis `--ad-*`, com modo escuro).

## Tipografia
**Inter** (SIL OFL 1.1, licença e arquivos em `assets/brand/fonts/`). Títulos em SemiBold com espaçamento -0,03 em; corpo em Regular. No logo o texto já é path, não precisa instalar a fonte.

## Como usar o logo
- Espaço livre ao redor: pelo menos a altura da barra de claquete.
- Tamanho mínimo: símbolo 16 px; lockup 96 px de largura.
- Fundo claro: `logo-light.svg`. Fundo escuro ou foto: `logo-dark.svg`. Em 1 cor: `icon-mono*.svg`.
- Refazer tudo: `python3 assets/brand/src/build_svgs.py && node scripts/brand_export.mjs`.

## O que não fazer
- Não girar, esticar, sombrear ou trocar as cores do símbolo; o amarelo fica só na barra.
- Não pôr o símbolo colorido sobre fundo violeta parecido (use `icon-mono-white.svg`).
- Não escrever o nome em maiúsculas, com espaço ("Ad Wright") ou com outra fonte.
- Não usar o amarelo para texto sobre fundo claro (contraste insuficiente).
- Não pôr a tagline em português e inglês misturadas na mesma frase.
