---
name: motion-2d
description: Builds 2D motion films and kinetic typography on canvas with lib/cena.js and lib/motion.js, as pure functions of time rendered frame by frame at 30 or 60 fps with real motion blur. Covers springs, blur-in headlines, glass cards, lit pills, cursor and tap, phone mockups, camera zoom, light-field backgrounds, seeded grain, brand opening and end card. Use when the user asks for "motion 2D", "tipografia cinética", "anúncio de aplicativo", "animar a interface", "filme em canvas", "muitas variações rápidas", "render em minutos", "cena em lib/cena.js", or an ad that shows app UI. For object-and-lens films use 3d-fotorrealista; for cut timing use edicao.
metadata:
  short-description: "Filmes 2D e tipografia cinética em código, quadro a quadro com desfoque real. Use em "animação", "texto animado", "motion", "vídeo com telas do produto"."
---

# Motion 2D

## 1. Purpose
Produce a vertical film in the 2D engine (`lib/cena.js` on top of `lib/motion.js`): fastest path to app-interface ads, kinetic typography and many variations, rendering in minutes.

## 2. When to use / not use
- Use when the selling point is an app interface or a message, many variations are needed, or render time must be minutes. Rule of thumb from the manual: object, finish or "brand-commercial look" means 3D; interface, volume and speed mean 2D.
- 3D object films, lens and glass: `3d-fotorrealista`.
- Where cuts, hooks and captions land: `edicao`. Brand colors, fonts, logo: `identidade-visual`.
- Many films from one mold: `variacoes-em-lote`.

## 3. Inputs
Ask for: script and approved voice (`vo.json`), real screens or captures of the product, brand kit (`marca.json`), duration, CTA.
Infer: 1080x1920, 60 fps final, 30 fps preview, theme `claro` or `escuro`, style `limpo` or `impacto`.
Never invent UI the product does not have; use real captures or mark placeholders.

## 4. Workflow
1. Scaffold: `node fabrica.mjs novo <id> "<title>" [folder]` (copies `exemplos/demo`: `index.html`, `film.js`, `film.json`, `trilha.json`, `roteiro.json`).
2. Put the brand in `lib/marca.json` or in `window.MARCA` in the film's `index.html`, before `film.js`. Precedence: built-in default, then `lib/marca.json`, then `window.MARCA`.
3. Build the voice and `vo.json` first (`scripts/vo_montar.py`). In `film.js` anchor every scene with `S.wt(VO, 'word')` and `ph(VO, i)`.
4. Compose scenes with the primitives in [references/primitivas-cena.md](references/primitivas-cena.md). One main reading per frame, one idea per scene, new element every 2 to 4 s.
5. Apply the visual rules (section 5 table) and the recipes in [references/receitas.md](references/receitas.md).
6. List sound hits in `HS` (time, label, sound) so `sfx.mjs` places an effect on every visual event.
7. `node fabrica.mjs audio <film>`, then `node fabrica.mjs contato <film>` and read the sheet at half size.
8. `node fabrica.mjs previa <film>` (30 fps, no blur). STOP: send the preview, wait for approval.
9. `node fabrica.mjs final <film>` (60 fps with motion blur), then `node fabrica.mjs checar entrega/finais/<film>.mp4`.
10. Critics: `critica-e-qualidade`. Delivery: `entrega`.

## 5. Quality gates
| Gate | Command / measure | PASS | FAIL |
|---|---|---|---|
| Render contract | Render the same frame twice (`node vendor/motion-reel/skills/motion-reel/scripts/render.mjs --film <film> --format 9x16 --at 3.2` writes `out/<film>/stills/t3.200_9x16.png`), copy the first result aside, and compare with `cmp` | identical bytes | any difference |
| No forbidden calls | `grep -nE "Math\.random\|setTimeout\|requestAnimationFrame\|Date\.now" <film>/film.js` | no output | any hit |
| Anchoring | contact sheet stderr has no "não encontrada" | 0 | any |
| Main subject size | contact sheet | subject 55% to 75% of the width, cropped UI rather than a small full UI | small centered UI |
| Dark floor | frame luminance 5th percentile, `signalstats` on a dark scene | at most 8/255 | washed black |
| Text legibility | half-size contact sheet | text to read at least 30 px letter height, contrast 4.5:1 or more | unreadable |
| Safe zone | `FORMAT.safe` in `lib/motion.js` for 9x16 (left 72, top 250, right 150, bottom 430 px) | content inside; at least the global minimum (bottom 380, sides 60) | any text cut |
| Variety | `scdet` count (see `edicao`) | 10 to 12 shots in 30 s | fewer, or all dissolves |
| Final spec | `node fabrica.mjs checar <mp4>` | PASSA | FALHA |

Style rules that do not bend: real product UI only; no "template" look (centered title on gradient, everything fading in); one display font, one UI font, one accent color; two color worlds, switching at the script's turn; mixed case, weight 500 to 600, at most 5 words on screen, one accent word in another family.

## Talking to the user
Say "vou montar as cenas em código e mostrar uma prévia curta antes do filme final". Show stills or the preview, not code. Describe choices in visual terms ("o título entra com um leve salto") not in terms of functions.

## 6. Tools & scripts
- Run: `node ${CLAUDE_PLUGIN_ROOT}/fabrica.mjs novo <id> "<Title>"` (new film).
- Run: `node ${CLAUDE_PLUGIN_ROOT}/fabrica.mjs audio <film>`, `node ${CLAUDE_PLUGIN_ROOT}/fabrica.mjs contato <film>`, `node ${CLAUDE_PLUGIN_ROOT}/fabrica.mjs previa <film>`, `node ${CLAUDE_PLUGIN_ROOT}/fabrica.mjs final <film>`.
- Run: `python3 ${CLAUDE_PLUGIN_ROOT}/scripts/variante.py <film> <suffix> [--tema escuro] [--estilo impacto] [--voz <wav>]` (theme, style or voice variants).
- Run: `node ${CLAUDE_PLUGIN_ROOT}/vendor/motion-reel/skills/motion-reel/scripts/render.mjs --film <film> --format 9x16 --at 3.2` (still; also `--strip a:b:n`, `--hits`, `--poster`).
- Run: `node ${CLAUDE_PLUGIN_ROOT}/fabrica.mjs demo` (worked example end to end).
- Building blocks used inside `film.js`: `${CLAUDE_PLUGIN_ROOT}/lib/cena.js` (scene primitives), `${CLAUDE_PLUGIN_ROOT}/lib/motion.js` (engine), `${CLAUDE_PLUGIN_ROOT}/lib/marca.json` (brand tokens), `${CLAUDE_PLUGIN_ROOT}/lib/index.template.html` (page template).

## 7. Pitfalls
- `Math.random`, timers or state between frames: renders differ. Use `M.noise1`, `M.hash01`, `M.mulberry32` and compute from `t`.
- Linear easing reads as slides. Use springs (`SPRING.snappy` for UI, `SPRING.gentle` for camera) or `E.outCubic`.
- Blurring the whole sentence at once: blur word by word with 60 ms between words.
- Hard shadows on glass cards: use long, diffuse shadows and a 1 px light border.
- Scale zoom by linear interpolation looks stuck at high zoom: interpolate in log space.
- Dark to light cut makes the eye blink; use a dive exit from light to light or dark to dark.
- Flat gradient for the whole film: use `bgCampos` or two worlds.
- Grain with `Math.random`: use `S.grain(ctx, t, amt)` (seeded), applied after blur in `post`.
- Title in a serif fallback: list the weight or italic in `fonts` of `M.film` or `FONTES_EXTRA`.
- A logo must be the brand's file, not redrawn; the assembled logo ends identical to the file.

## 8. References
- [docs/06](../../docs/06-tecnicas-de-motion.md): principles, recipes, render contract, launch-film look
- [docs/10](../../docs/10-look-dev.md): look-dev rounds and rubric calibration
- [docs/09](../../docs/09-pesquisa-de-referencias.md): the 12 rules of the expensive look
- [references/primitivas-cena.md](references/primitivas-cena.md)
- [references/receitas.md](references/receitas.md)
- [references/tipografia-cinetica.md](references/tipografia-cinetica.md)
