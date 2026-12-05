---
name: identidade-visual
description: Builds a brand kit that feeds every film, landing page and app of one project - logo (vector first), color palette, typography, design tokens in JSON and CSS, and reusable components that exist both as web UI and as scene primitives in lib/cena.js. Includes a contrast gate and a three-direction approval step. Use when the user asks for "identidade visual", "kit de marca", "design system", "tokens", "paleta de cores", "tipografia da marca", "componentes reutilizáveis", "colocar a marca nos filmes", "marca.json", or when a film must look like one brand. For the motion itself use motion-2d; for 3D logos use 3d-fotorrealista.
---

# Identidade visual

## 1. Purpose
Define a brand once (logo, colors, type, tokens, components) so films, pages and apps of the same project read as one brand, with the same file driving the code.

## 2. When to use / not use
- Use when starting a client or project, when films look generic, or when the same look is needed in video and web.
- Scene-by-scene motion: `motion-2d`. Cut timing and captions: `edicao`.
- 3D logo or objects: `3d-fotorrealista`.
- Measuring a competitor's look: `engenharia-reversa` (palette, grid and type of the best 5 to 10 references).
- Delivering the files: `entrega`.

## 3. Inputs
Ask for: audience, tone, competitors, what the brand must not look like, existing logo (vector SVG preferred), colors, fonts and their licenses, product screens.
Infer: if there is no logo, a monogram from `logoMarca()`; if there are no fonts, the OFL pair in `lib/fonts/` (Urbanist for display, Inter for UI).
Client material stays in the client's folder (for example `criativos/<client>/brand/`), never in the public repository.

## 4. Workflow
1. **Brand brief**: audience, tone, competitors, what to avoid. Write it in `brand/brand.md`.
2. **Measured references**: palette, type, grid and motion of 5 to 10 leaders in the segment (`docs/09`, `docs/15`).
3. **Three directions**, each as one still board (use `canvas-design` or `hallmark` if installed). STOP: the user picks one.
4. **Tokens** ([references/tokens.md](references/tokens.md)): one `brand/tokens.json` compatible with `lib/marca.json`; derive `brand/tokens.css`; run the contrast gate.
5. **Logo**: vector SVG as master. For film use: `node scripts/util/svg2png.mjs logo.svg logo.png 1200` (transparent PNG, height in px). For 3D, extrude from the SVG, never from the PNG.
6. **Type**: at most two families (display and UI); license that allows video use. Register both in the film's `index.html` with `@font-face`, keeping the names `Display` and `UI`, or change `fontes` in `marca.json`.
7. **Components** ([references/componentes.md](references/componentes.md)): specify each once (props, states, motion), build the web version, and map it to the scene primitive of `lib/cena.js` that renders the same thing in a film.
8. **Apply to a film**: put the brand in `lib/marca.json` or `window.MARCA` in the film's `index.html`; render the end card and one scene (`node fabrica.mjs previa <film> --de 0 --ate 4`, and a still of the end card). STOP: the user approves the look on screen.
9. **Package** the kit (section 6) and hand it to `entrega`.

## 5. Quality gates
| Gate | Command | PASS | FAIL |
|---|---|---|---|
| Text contrast | `node skills/identidade-visual/scripts/contraste.mjs brand/tokens.json` | every listed pair at least 4.5:1 | any FAIL line |
| Accent area | review stills | accent in at most 8% of the frame area | accent everywhere |
| Fonts | count families in `tokens.json` | at most 2 families, license allows video | a third family, or unknown license |
| Logo source | file type check | master is SVG; film PNG made from it | logo traced from a raster |
| Token sync | `node skills/identidade-visual/scripts/tokens-css.mjs brand/tokens.json brand/tokens.css` then diff | CSS regenerated with no manual edits | hand-edited CSS that differs |
| Brand in film | previewed end card and one scene | colors, fonts, logo exact, readable at half size | default red palette still showing |
| Safe zone | contact sheet | logo and CTA inside the 9:16 safe zone | on platform UI |
| No third-party marks | review | generic icons for third-party brands unless the client has the right | a third party's logo as if it were the client's |

## 6. Tools & scripts
| Purpose | Plugin path | Repository command |
|---|---|---|
| Brand format read by films | `${CLAUDE_PLUGIN_ROOT}/lib/marca.json` | copy and edit; keys: `nome`, `cores`, `fontes`, `fim` |
| Brand loader and primitives | `${CLAUDE_PLUGIN_ROOT}/lib/cena.js` | `MARCA`, `C`, `logoMarca`, `endCard`, `pill`, `card` |
| Page template with variation hooks | `${CLAUDE_PLUGIN_ROOT}/lib/index.template.html` | `window.MARCA`, `window.TEMA`, `window.ESTILO`, `window.FONTES_EXTRA` |
| Font files and licenses | `${CLAUDE_PLUGIN_ROOT}/lib/fonts/`, `lib/3d/assets/fonts/` | SIL OFL; see `lib/fonts/README.md` |
| SVG to PNG | `${CLAUDE_PLUGIN_ROOT}/scripts/util/svg2png.mjs` | `node scripts/util/svg2png.mjs <in.svg> <out.png> [height=1200]` |
| Tokens to CSS | `${CLAUDE_PLUGIN_ROOT}/skills/identidade-visual/scripts/tokens-css.mjs` | `node skills/identidade-visual/scripts/tokens-css.mjs <tokens.json> [out.css]` |
| Contrast check | `${CLAUDE_PLUGIN_ROOT}/skills/identidade-visual/scripts/contraste.mjs` | `node skills/identidade-visual/scripts/contraste.mjs <tokens.json>` |
| Animated logo sequence | `${CLAUDE_PLUGIN_ROOT}/ae/logo3d` | `logoSeqImages`, `logoSeq` in `lib/cena.js` |
| Style frames for 3D worlds | `${CLAUDE_PLUGIN_ROOT}/templates/quadros-de-estilo.md` | fill per round |

Kit folder to deliver (per client): `brand/brand.md`, `tokens.json`, `tokens.css`, `marca.json` (same content as `lib/marca.json` format), `logo.svg`, `logo.png`, `fonts/` with licenses, `components/` (specs and web code), `board-direcao.png`.

## 7. Pitfalls
- Only `lib/marca.json` and `window.MARCA` are read by the 2D films; a client's `marca.json` in another folder does nothing until it is pasted into `window.MARCA` of that film's `index.html`.
- An accent color that fails 4.5:1 as text is fine for fills and pills with light text; use a separate text-safe tone for words.
- Several accents: one base, one accent. Dark mode is two worlds, not an inversion.
- Redrawn logos drift in color and shape: use the file.
- Inventing product UI for components: screens in films come from real captures only.
- Fonts with unknown license: confirm it covers video before distributing.
- Variants by color are done with a `window.MARCA` override in a copied film (see `variacoes-em-lote`), not by editing the shared `lib/marca.json` mid-batch.

## 8. References
- [docs/10](../../docs/10-look-dev.md): approving the look before building; the same method applies to a brand board
- [docs/06](../../docs/06-tecnicas-de-motion.md): 2D engine and brand opening
- [docs/09](../../docs/09-pesquisa-de-referencias.md): measuring references
- [docs/15](../../docs/15-engenharia-reversa.md): system as a specification (palette, type, grid, rhythm)
- [references/tokens.md](references/tokens.md)
- [references/componentes.md](references/componentes.md)
