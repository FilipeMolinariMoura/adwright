# Como escrever um filme com `lib/3d`

O filme é uma página `index.html` que carrega um módulo `film.js`. O módulo monta o estúdio, descreve os planos e expõe `window.seek(t)`. Tudo é função pura de (tempo, índice da amostra): sem relógio, sem `Math.random`, sem estado acumulado.

```js
import { Pipeline } from '../../lib/3d/pipeline.js';
import { createStudio } from '../../lib/3d/studio.js';
import { buildPhone } from '../../lib/3d/models.js';

const pipe = new Pipeline(canvas, 1080, 1920);
const S = await createStudio(pipe, '../../lib/3d/assets/');
const stage = {
  scene: S.scene, camera: S.camera, floor: S.floor, floorUniforms: S.floorUniforms, mirror: S.mirror,
  prepare(t) { /* uma vez por quadro: redesenhar as telas */ },
  update(t)  { /* por amostra: posicionar objetos; devolver { pos, target, fov, focus, aperture } */ },
  sample(s)  { S.sampleLights(s); },   // por amostra: cada luz num ponto da sua área
  // glassLayers: () => [[...], [...]]  // opcional: vidro atrás de vidro, de trás para a frente
};
window.seek = (t) => pipe.render(stage, t, { spp, fps, typeTex, frame });
window.filmReady = true;
```

## Passo a passo
1. Carregue `vo.json` e monte uma tabela `T` com o instante de cada palavra que importa e uma tabela `CUT` com os cortes: início da palavra menos 2 quadros.
2. Descreva cada plano como um objeto com quatro partes: mundo de luz, o que as telas mostram em `t`, função `at(t)` que posiciona objetos e devolve a câmera, e a legenda.
3. Escreva a câmera em linguagem de fotografia: uma função `camOf(posição, alvo, mm, ponto de foco, f-stop)`. Campo de visão vertical `fov = 2 * atan(18 / mm)`; raio da abertura `focal / (2 * f-stop)`.
4. Use um `on()` (início audível medido) para tudo que precisa bater na palavra.
5. Exponha `window.HITS_S` (segundos, rótulo, som) e `window.SHOTS`; `node lib/3d/render.mjs --film <film> --meta` grava `trilha.json` e `out/<film>/hits.json` para os scripts de áudio.
6. Folha de contato a cada mudança (24 spp) e tiras densas a 15 fps das ações.

## Unidades e modelagem
Centímetros. Toda aresta com raio (`slab()` extruda contornos com chanfro). Aparelhos genéricos, sem logotipo nem modelo de terceiros. Telas com conteúdo real desenhado como canvas em função do tempo (cor e emissão), mais uma luz retangular fraca na frente da tela.

## Legendas
2D por cima, curtas, caixa baixa, uma palavra de acento em itálico serifado, cada palavra no instante em que é dita. Tinta escolhida pelo que está atrás; o contraste é medido no quadro renderizado (`--contrast`).

## Acabamento
Depois da soma, na ordem: bloom e halação (só emissivos), aberração cromática lateral, vinheta, exposição, tone mapping de filme (ACES), gradação, legendas, grão e dither. `pipe.acabamento = 'motor' | 'limpo'`; `--limpo <arquivo>` grava também o master sem grão, vinheta, halação e aberração.

## Amostras por quadro
128 é o piso para desfoque de texto; 192 a 256 em movimento; 768 em quadro parado. Em 60 fps o obturador cobre metade do tempo de 30 fps: dá para usar menos amostras com o mesmo resultado percebido. Máquina fraca: baixe as amostras antes de baixar a resolução.
