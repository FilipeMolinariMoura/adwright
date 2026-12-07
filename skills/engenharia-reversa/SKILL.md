---
name: engenharia-reversa
description: Turns a reference ad into numbers, then into a system, a script template, a faithful clone, variations and a version better than the reference. Use when the user asks "faz igual a este vídeo", "clona este anúncio", "engenharia reversa", "decupa este vídeo", "analisa este anúncio", "quero o mesmo estilo", "referências do meu nicho", "o que faz esse anúncio funcionar", or attaches reference videos. Copies language (rhythm, rhetoric, kinetic type, camera), never the brand, literal text, footage or music. Runs scripts/engenharia_reversa.py, builds the decoupage and the system file, and hands the template to roteiro-e-copy. Not for writing the new script alone (roteiro-e-copy).
metadata:
  short-description: "Transforma um anúncio de referência em números, modelo de roteiro e clone fiel, copiando o jeito e nunca a marca. Use em "faz igual a este vídeo", "clona este anúncio", "analisa este anúncio"."
---

# Engenharia reversa

## Purpose
Convert a reference ad into a specification: measured sheet, shot-by-shot breakdown, system, voice ruler and script template. Then clone it faithfully, vary it, and only then beat it.

## When to use / not use
- Use whenever the user has a reference ("igual a este"), or wants the style of the best ads of a niche.
- No reference and no style to match: start at [roteiro-e-copy](../roteiro-e-copy/SKILL.md).
- Looking for a look from public thumbnails and ad libraries, with no video file: see [references/pesquisa.md](references/pesquisa.md).
- Golden rule: **copy the language, never the brand.** Name, mascot, slogan, footage, music and literal text belong to the maker.

## Inputs
- Reference videos (a phone screen recording works; the platform interface stays in the frame, so note the useful crop). Discard the first frames, which often show the end of the previous video, and do not describe people who are not part of the ad.
- Client brand (`marca.json`, format of `lib/marca.json`), product, audience, CTA.
- Keep references in the client folder (`criativos/<client>/`), outside the public repository.

## Workflow
1. **Measure** (automatic sheet):
   ```bash
   uv run scripts/engenharia_reversa.py ref01.mp4 ref02.mp4 --saida criativos/<client>/engenharia-reversa
   ```
   Per video it writes `folha.jpg`, `trocas/`, `audio.wav`, `fala.json`, `voz.wav` and `trilha.wav` (if demucs exists), `dados.json` and `relatorio.md` (cuts, mean shot length, first word, words per minute, pauses, palette).
2. **Break down shot by shot**: open frames at 10 fps over the whole film and 30 fps around each transition (the acceleration curve lives in the middle frames). Fill the skeleton of `relatorio.md`; see [references/decupagem.md](references/decupagem.md). Name the motion vocabulary with programmable parameters. Separate real 3D from 2D with glow and shadow.
3. **Write the system** when two or more references share a studio or genre: palette per "world", typography as fractions of the frame width, 9:16 grid and safe zones, rhythm rules with numbers, rhetorical structure, scene library, and what is brand versus genre language. Two references per agent in parallel, outputs in files (`decupagem-refNN.md`, `sistema-<style>.md`).
4. **Voice ruler**: from the separated voice measure syllables/s, pitch range, how each statement ends, pauses. Details and numbers: [voz-dirigida](../voz-dirigida/SKILL.md).
5. **Script template and variation matrix**: structure and time of each block, without the reference text. Hand over to [roteiro-e-copy](../roteiro-e-copy/SKILL.md). First script of each template is a near-literal clone.
6. **Copy check before any voice**: `python3 scripts/conferir_copia.py roteiros.json refs/*.json` (gate below).
7. **Faithful clone** with a guide voice (the film readjusts when the final voice arrives, because everything is tied to words). Build with [motion-2d](../motion-2d/SKILL.md) or [3d-fotorrealista](../3d-fotorrealista/SKILL.md) and [edicao](../edicao/SKILL.md).
8. **Side-by-side check** (below), plus frame-by-frame comparison with the `reanimate` skill (needs Bun). STOP: the comparison is approved before any variation.
9. **Variations** one axis at a time: [variacoes-em-lote](../variacoes-em-lote/SKILL.md).
10. **Better than the reference**, only after the clone is approved: real product interface instead of a generic card; 60 fps, real motion blur, depth of field where the reference uses 2.5D; effects tied to every visual event and a bed that clears before the turns; intonation measured against the ruler; closing card with the brand and the next step.

```bash
ffmpeg -i clone.mp4 -i ref01.mp4 -filter_complex "[0:v]scale=-2:1280[a];[1:v]scale=-2:1280[b];[a][b]hstack" -an lado-a-lado.mp4
uv run scripts/folha_contato.py clone.mp4 --n 12
```
(zsh: write the options directly in the command; an unquoted `$FLAGS` is not split.)

## Quality gates
| Gate | PASS | FAIL | Command |
|---|---|---|---|
| Sheet exists | `relatorio.md` and `dados.json` per reference | missing | step 1 |
| Decoupage | every shot has start/end, speech, on-screen text, background, motion in/out, transition, sound | a shot without them | read `decupagem-refNN.md` |
| Copy | 0 lines with 4+ words in a row equal to a reference | any hit | `python3 scripts/conferir_copia.py roteiros.json refs/*.json` |
| Word sync | common word within -50 to +150 ms of the audible onset; punch word 100 to 300 ms early | outside | `uv run scripts/inicios.py <film>` then compare with the film's times |
| Clone | rhythm (cuts, mean shot length), text scale, brightness and color turns match the reference side by side | visible mismatch | side-by-side video + `reanimate` |
| No invented proof | no testimonial, client count or result that does not exist | any | read the script |

## Talking to the user
Say "vou ler o vídeo que você mandou e anotar o ritmo, os cortes e a voz; vou copiar o jeito, nunca a marca nem as palavras". Never describe the person's reference as something to be copied literally. Show the finding as three or four plain bullets, not the whole sheet.

## Tools & scripts
- Run: `uv run ${CLAUDE_PLUGIN_ROOT}/scripts/engenharia_reversa.py <video1.mp4> [video2.mp4 ...] --saida criativos/<client>/engenharia-reversa` (measure; options `--limiar 8 --fps-folha 2 --lingua pt --sem-separar`).
- Run: `uv run ${CLAUDE_PLUGIN_ROOT}/scripts/folha_contato.py <video.mp4> --n 12` (contact sheet of the clone or the reference).
- Run: `python3 ${CLAUDE_PLUGIN_ROOT}/scripts/conferir_copia.py <roteiros.json> <ref.json|ref.txt> [...]` (copy check before any voice).
- Voice ruler of the reference: see [voz-dirigida](../voz-dirigida/SKILL.md) (`${CLAUDE_PLUGIN_ROOT}/scripts/voz_regua.py`).
- Reference sheet model: `${CLAUDE_PLUGIN_ROOT}/templates/referencias.md`.

## Pitfalls
- Trusting a still frame: motion curves hide in the middle frames; open 30 fps around transitions.
- Describing the platform interface or the previous video as part of the ad.
- Skipping the clone and going straight to variations: there is then no baseline to calibrate against.
- Third-party brand used as if it were the client's. Channel logos only to show an integration, under the owner's brand rules, and keep a version with a generic icon (the ad platform may reject the logo).
- Invented testimonial, customer count or result. Synthetic narration must follow the ad platform policy.
- Reading the reference as proof of performance: days running is a hint, not a result.

## References
- [references/decupagem.md](references/decupagem.md): breakdown fields, motion vocabulary, system outline.
- [references/pesquisa.md](references/pesquisa.md): reading references without downloading videos, honesty notes, the 12 rules.
- [docs/15 Engenharia reversa](../../docs/15-engenharia-reversa.md), [docs/09 Pesquisa de referências](../../docs/09-pesquisa-de-referencias.md).
