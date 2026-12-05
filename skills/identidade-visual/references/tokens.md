# Tokens: JSON e CSS

## Formato (`brand/tokens.json`)
É um superconjunto de `lib/marca.json`. Os filmes 2D leem `nome`, `cores`, `fontes` e `fim`; qualquer outra chave é ignorada pelo motor e serve à web.

```json
{
  "nome": "Padaria Exemplo",
  "cores": {
    "destaque": "#D7263D", "destaqueEscuro": "#A51D2F", "destaqueClaro": "#EF4259",
    "papel": "#F4F1EE", "papel2": "#E9E4DF",
    "tinta": "#1E1C1D", "tinta2": "#57524F", "mudo": "#9B948F",
    "escuro": "#0B0A0A", "escuro2": "#171314",
    "texto": "#F6F3F1", "texto2": "#CFC7C4"
  },
  "fontes": { "display": "Display", "ui": "UI" },
  "fim": { "titulo": "Peça *hoje*", "sub": "Uma frase curta", "cta": "Pedir agora", "rodape": "" },
  "espaco": { "base": "8px" },
  "raios": { "card": "34px", "pilula": "999px" },
  "movimento": { "mola": "snappy" },
  "pares": [["tinta", "papel"], ["tinta2", "papel"], ["texto", "escuro"]]
}
```

Chaves de cor que o motor usa: `destaque`, `destaqueEscuro`, `destaqueClaro`, `papel`, `papel2`, `tinta`, `tinta2`, `mudo`, `escuro`, `escuro2`; opcionais `texto`, `texto2` (texto claro sobre fundo escuro) e `campos` (`[[hex, alfa], ...]`, campos de luz do fundo escuro). `fim.titulo` aceita `*acento*`.

`pares` (opcional) lista os pares texto/fundo a conferir; sem ele, o script usa um conjunto padrão.

## Como a marca chega ao filme
Ordem, do mais fraco ao mais forte: padrão do motor, `lib/marca.json`, `window.MARCA` no `index.html` do filme (antes do `film.js`). Para um cliente, cole o JSON em `window.MARCA` do filme dele, ou copie para `lib/marca.json` se o repositório inteiro é daquele cliente.

## Gerar o CSS
```bash
node skills/identidade-visual/scripts/tokens-css.mjs brand/tokens.json brand/tokens.css
```
Gera `:root { --cores-destaque: #...; --fontes-display: ...; }` a partir de `cores`, `fontes`, `espaco`, `raios`, `sombras` e `movimento`. Nunca edite o CSS à mão: mude o JSON e gere de novo.

## Conferir o contraste
```bash
node skills/identidade-visual/scripts/contraste.mjs brand/tokens.json
```
Imprime `PASS` ou `FAIL` por par (razão WCAG, mínimo 4,5:1) e sai com código 1 se algum falhar. Texto sobre o acento (por exemplo branco sobre `destaque`) entra em `pares` como `["texto", "destaque"]` quando existir a cor `texto`.

## Escolhas de partida
- Uma base neutra e um acento; acento em no máximo 8% da área do quadro.
- Duas famílias: uma grotesca (display e UI) e, se quiser, uma serifada itálica só para a palavra de acento.
- Preto do mundo escuro com percentil 5 de luminância de no máximo 8/255; branco do mundo claro perto de 225, não neutro cinza (osso quente).
- Fontes variáveis com peso 100 a 900 e acentos do português.
