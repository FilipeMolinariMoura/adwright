---
name: 3d-fotorrealista
description: Photoreal product films in three.js on the GPU with lib/3d. Each frame is the average of N full renders (accumulation, not ray tracing) with real lens depth of field, motion blur and soft shadow, studio light, physical materials, glass and screens with real content, plus look-dev before building. Use when the user asks for "filme de produto", "3D fotorrealista", "cara de comercial de marca", "luz de estúdio", "vidro", "logo 3D", "look-dev", "quadros de estilo", "teste de movimento", "render lento" or "objeto flutuando". For app-interface ads and fast variations use motion-2d; for cut timing use edicao.
metadata:
  short-description: "Filmes de produto em 3D fotorrealista com three.js: luz de estúdio, vidro, telas, profundidade de campo. Use em "vídeo 3D", "filme de lançamento", "foto de produto animada"."
---

# 3D fotorrealista

## 1. Purpose
Produce vertical product films that read as studio photography: one engine (`lib/3d`) whose frame is the sum of many renders, a look approved on four stills before any long render, and a rubric that decides when it ships.

## 2. When to use / not use
- Use when the object, finish or "brand commercial" look sells the piece, and there is time budget for roughly 35 to 40 minutes of final render per 35 s of film on a laptop-class GPU (the manual's example machine is an Apple M1 Pro; scale to yours).
- App-interface ads, many variations, minutes of render: `motion-2d`.
- Cut timing, hook, captions: `edicao`. Brand colors and vector logo: `identidade-visual`.
- Several films from one mold: `variacoes-em-lote` (one heavy render at a time).

## 3. Inputs
Ask for: product or object list, what each script line should become as a physical object, brand colors and vector logo (SVG), real screen content to show, duration, CTA.
Infer: 1080x1920; two light worlds (dark, then light bone, then dark) with the switch at the script turn; generic devices without third-party logos.
Do not start the film without approved style frames.

## 4. Workflow
1. **Treatment in one sentence**: where the film happens, and that every scripted idea becomes a physical object.
2. **Look-dev** ([references/lookdev.md](references/lookdev.md)): 3 to 4 style frames (hero of the first world, macro of the hardest material, the other light world, end card with type) plus a 4 s motion test. Fill `templates/quadros-de-estilo.md`.
   - Frames: `node lib/3d/render.mjs --film <film> --at 2.6,10.5,21.4,33 --spp 768`
   - Motion test: `node lib/3d/render.mjs --film <film> --range 0:4 --fps 30 --spp 256 --mp4 out/teste-movimento.mp4`
   - Write the 1 to 10 scale before looking (10 = indistinguishable from studio product photography, 5 = a pretty render anyone recognizes as 3D), then list what helps and hurts each frame, then score. Ask someone who did not build them for a second reading.
   - STOP: the requester approves frames and motion test.
3. **Write the film** ([references/escrever-um-filme.md](references/escrever-um-filme.md)): a page `index.html` plus `film.js` that exposes `window.seek(t)`. Times come from `vo.json`; cuts at word start minus 2 frames; hits at the audible onset (`edicao`).
4. **Draft with `--meta` and a 24-spp contact sheet** after every change: `node fabrica.mjs contato <film>`. Render dense strips (15 fps) of key actions; a contact sheet will not show a turn that lacks weight.
5. **Measure** (section 5), fix, repeat. Independent critics only after the builder rounds (`critica-e-qualidade`).
6. `node fabrica.mjs audio <film>`, then `node fabrica.mjs previa <film>` (30 fps, 128 spp). STOP: send the preview, wait for "pode montar o final".
7. `node fabrica.mjs final <film>` (60 fps, 192 spp). Then `node fabrica.mjs checar entrega/finais/<file>.mp4`. Check the file date with `ls -l` before opening it.

## 5. Quality gates
| Gate | Command | PASS | FAIL |
|---|---|---|---|
| Dark floor | 5th percentile of luminance of each dark still, [references/lookdev.md](references/lookdev.md) section "Medir" | at most 8/255 | milky black (for example 23/255) |
| Light world peak | peak luminance of light stills | near 225, below 235 | blown or neutral grey background |
| Caption contrast | `node lib/3d/render.mjs --film <film> --contrast` | at least 4.5:1 for ink and accent | any lower |
| Occupation | still review | main object 55% to 75% of width; at least 60% of the frame worked | empty bottom third, small object |
| Samples | `--spp` | still 768, motion 192 to 256, floor 128 | below 128 on blurred text |
| Contact gap | zoom on shadows | zero pixel gap between object and contact shadow | light gap (object floats) |
| Realism rubric | `templates/critica.md` | every score 8 or more per light world | any below 8, unless recorded in writing |
| Motion | strip at 15 fps plus a 640 px, 10 fps quick render | each shot has an action, not only drift | looks fine only still |
| One render at a time | process list before rendering | no other 3D render running | two renders sharing one GPU |
| Final spec | `node fabrica.mjs checar <mp4>` | PASSA | FALHA |

## Talking to the user
Say "vou montar uma cena 3D com luz de estúdio; primeiro três ou quatro quadros de estilo para você escolher o visual". The render takes minutes: say how long and that it is working. Show the style frames and ask "qual destes?".

## 6. Tools & scripts
- Run: `node ${CLAUDE_PLUGIN_ROOT}/fabrica.mjs verificar` (confirms the GPU path, WebGL).
- Run: `node ${CLAUDE_PLUGIN_ROOT}/fabrica.mjs contato <film>`, `node ${CLAUDE_PLUGIN_ROOT}/fabrica.mjs audio <film>`, `node ${CLAUDE_PLUGIN_ROOT}/fabrica.mjs previa <film> [--de S --ate S] [--spp N] [--fps N]`, `node ${CLAUDE_PLUGIN_ROOT}/fabrica.mjs final <film>`.
- Run: `node ${CLAUDE_PLUGIN_ROOT}/lib/3d/render.mjs --film <film> --meta` (events and bed points), `--contact` (sheet), `--contrast` (caption contrast), `--at t,t` (stills).
- Run: `bash ${CLAUDE_PLUGIN_ROOT}/scripts/finalizar3d.sh <film> [previa|final|contato|contraste|audio]` (shell wrapper; env `SPP`, `FPS`, `CRF`, `LIMPO=1`, `SEM_AUDIO=1`).
- Run: `node ${CLAUDE_PLUGIN_ROOT}/fabrica.mjs previa exemplos/bancada --de 0 --ate 4` (reference film, 4 s).
- Engine imports used in `film.js`: `${CLAUDE_PLUGIN_ROOT}/lib/3d/{pipeline,studio,models,screens}.js`. Style frame sheet: `${CLAUDE_PLUGIN_ROOT}/templates/quadros-de-estilo.md`.

## 7. Pitfalls (the engine already handles these; know them when extending `lib/3d`)
Full table in [references/armadilhas-e-materiais.md](references/armadilhas-e-materiais.md). The ones that bite most:
- `scene.environment` ignores `material.envMapIntensity`: assign `material.envMap` per material.
- Moving lights print N dots on polished surfaces: glass and chrome get specular from the environment only (`envSpecOnly`).
- Threshold bloom lights the whole light world: bloom only from an emissive pass (layer 1).
- Glass behind glass vanishes: render in layers, back to front (`glassLayers`).
- Large screen canvases redrawn per sample are tens of times slower: redraw once per frame in `prepare(t)`.
- Frontal framing of rulers or bars reads as a 2D chart: rotate object and camera, rake the light.
- Motion arriving before the word: hold, then resolve in 2 frames on the audible onset.
- Logos traced from PNG look soft: always from the vector, one piece per path, exact color.
- Timing a render without reading a pixel at the end reports less than the real time.
- Never run two heavy renders in parallel; agents in parallel test at 16 spp or fewer.

## 8. References
- [docs/10](../../docs/10-look-dev.md): look-dev, ruler, what makes frames read as photographs, cost per frame
- [docs/11](../../docs/11-3d-fotorrealista.md): accumulation pipeline, studio light, materials, commands, performance
- [docs/14](../../docs/14-estudo-de-caso-a-bancada.md): how to reproduce a full film, and the decisions that became rules
- [references/lookdev.md](references/lookdev.md)
- [references/escrever-um-filme.md](references/escrever-um-filme.md)
- [references/armadilhas-e-materiais.md](references/armadilhas-e-materiais.md)
