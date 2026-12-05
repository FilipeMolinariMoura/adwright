# Primitivas de `lib/cena.js` e `lib/motion.js`

Nomes conferidos nos `export` dos arquivos. Todas as funções são puras: dependem só de `t` (segundos) ou `u` (batidas).

## Esqueleto de filme
```js
import * as M from '../../lib/motion.js';
import * as S from '../../lib/cena.js';
const VO = await S.loadVO();                       // vo.json de scripts/vo_montar.py
const GRID = await (await fetch('beats.json')).json();
const wt = (w, o) => S.wt(VO, w, o);               // início da palavra; { after, end, nth }
function draw(ctx, u, t) { /* pinta o quadro inteiro só a partir de t */ }
M.film({ fonts: [S.fd(100, 800), S.f(40, 600)], images: {}, hits: HITS, draw,
         post(ctx, u, t) { S.grain(ctx, t, 0.028, false); } });
```
`M.film` carrega `beats.json` e `film.json`, instala `window.seek(t)` com desfoque de movimento por subquadros e, fora do render, um player (espaço, setas, `?format=9x16`).

## Marca e tema
`MARCA`, `C` (paleta: `C.acc`, `C.accHi`, `C.ink`, `C.paper`, `C.dark`...), `THEME`, `STYLE`, `rgba(hex, a)`, `f(size, weight)` (UI), `fd(size, weight)` (display), `fdi` (display itálico), `bgText(cor)`.

## Tempo e curvas
`pr(t, a, b)` progresso 0..1, `win(t, a, b)`, `env(t, a, b, din, dout)` janela com entrada e saída, `sp(t, t0, stiff, damp)` mola de entrada. Em `M`: `clamp`, `lerp`, `E.*` (`outCubic`, `inOutCubic`, `outBack`, `outExpo`...), `spring`, `SPRING.snappy|bouncy|gentle|wobbly`, `springU`, `springKeys`, `wobble`, `ring`, `kf`, `bump`, `shake`, `noise1`, `hash01`, `mulberry32`.

## Fundos, camadas, vidro
`bgLight`, `bgDark`, `bgCampos` (campos de luz lentos; `marca.cores.campos`), `grain`, `layer`/`put`/`group` (camada com alfa, desfoque, escala, rotação), `card`, `clipR`, `vidro` (vidro com desfoque real do fundo), `blurZoom`, `lightSweep`, `bloomRing`.

## Texto
`headline(ctx, t, W_('Linha um | linha *acento*'), { y, size, weight, t0, t1, stagger, accent })`, `txt`, `measure`, `M.fitSize`, `M.layout`.

## Interface
`pill`, `chip`, `cursor`, `tap`, `ripple`, `phone`, `statusBar`, `chrome`, `appCard`, `fieldText`, `focusRing`, `avatar`, `qrCode`, `scanner`, ícones `I.*` (`I.arrow`, `I.check`, `I.plus`, `I.warn`...), `box`/`pt` (coordenadas normalizadas dentro de uma tela), `routePath`/`along`.

## Marca e fecho
`logoMarca` (ícone desenhado em código), `endCard(ctx, t, t0, IMG, { dark, title, sub, cta, foot, icon, logoSize })` com textos padrão de `MARCA.fim`, `logoSeqImages` e `logoSeq` (sequência de PNG de logo animado).

## Narração
`loadVO`, `wt(VO, palavra | [grafias], { after, end, nth })`, `wt2`, `ph(VO, i)` (frase i: `{t0, t1, texto}`). Palavra ausente imprime `wt: palavra não encontrada`.

## Formato
`M.FORMAT` (`name`, `w`, `h`, `safe`, `pick({ '16x9': a, '9x16': b, '1x1': c })`), `M.W`, `M.H`. Para 9x16 `FORMAT.safe` reserva esquerda 72, topo 250, direita 150 e base 430 px. Nunca use tarja preta: faça o layout por formato.
