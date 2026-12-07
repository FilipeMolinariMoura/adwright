---
name: edicao
description: Complete video assembly for ads and organic clips built in code. Pins every cut, caption and effect to a spoken word, sets rhythm per piece type, builds the first-1.5-second hook, picks the right kind of turn (virada), designs captions and punch words, keeps the camera always moving, and closes with a CTA. Use when the user asks to "montar o filme", "editar o vídeo", "cortar na palavra", "ritmo do anúncio", "melhorar o gancho", "legenda queimada", "palavra-soco", "o vídeo está parado", "a virada não bate", "fecho e CTA", or says the picture does not follow the voice. Not for voice generation, sound mix or final delivery checks.
metadata:
  short-description: "Montagem completa presa às palavras faladas: cortes, ritmo, legendas, gancho e câmera. Use em "monta o vídeo", "corta no ritmo", "legenda", "gancho do vídeo"."
---

# Edição: a montagem completa

## 1. Purpose
Turn an approved voice take and a script into a film where every scene, word on screen and effect is anchored to a spoken word, the hook lands in 1.5 s, and nothing sits still. This is the core of the editing method.

## 2. When to use / not use
- Use after the voice is approved and `vo.json` exists, for any 9:16 ad, organic reel, UGC-style or explainer.
- Building the 2D scenes themselves: `motion-2d`. Building 3D shots: `3d-fotorrealista`.
- Voice take, pauses, pronunciation: `voz-dirigida`. Music, effects, mix: `som`.
- Rubric scoring and independent critics: `critica-e-qualidade`. Formats, safe zones, final check: `entrega`.
- Copying a reference video: `engenharia-reversa` first; this skill then builds the clone.

## 3. Inputs
Ask for: piece type (paid ad, organic, UGC, explainer, launch, testimonial), duration, platform, CTA text and channel, approved script, brand tokens (`identidade-visual`).
Infer: format 1080x1920 at 60 fps final, 30 fps preview; engine (2D unless the object itself is the selling point).
Require before starting: `<film>/vo.json` and `<film>/audio/vo.wav` from `scripts/vo_montar.py`. Measure times on this final file, never on the raw take.

## 4. Workflow
1. **Anchor table.** Load `vo.json`; list every word that triggers something. Run `uv run scripts/inicios.py <film>` to get audible onsets (`assets/onsets.json`). Whisper `t0` leads the audible sound by up to about 0.25 s; anything that must "hit" uses the audible onset, or `t0 + 0.10` s if onsets are missing.
2. **Shot list.** One row per shot: trigger word, world (light/color), what moves, caption, sound hit. Use the rhythm table in [references/ritmo-por-tipo.md](references/ritmo-por-tipo.md). One idea per shot.
3. **Hook.** Design frame 0 to 1.5 s first (section 5, gate G5). Everything else follows.
4. **Choose the turn** (the visual pivot where the product or the answer enters) from [references/viradas.md](references/viradas.md). One main turn per film, placed at the script's turn.
5. **Write the film with `wt()`** (2D) or the equivalent word table (3D). No literal seconds in the film code. Scene cut = trigger word start minus 2 frames. Captions and punch words enter on the audible onset.
6. **Captions and punch words** per [references/legenda-e-soco.md](references/legenda-e-soco.md).
7. **Camera alive.** Every shot has constant-speed motion (push 2% to 6% or orbit 3 to 8 degrees; in 2D a slow scale or parallax drift). Max three strong camera moves per film.
8. **Close.** End card and CTA per section 7 below.
9. **Contact sheet and measurements.** In 2D, run `node fabrica.mjs audio <film>` first (the sheet needs `beats.json`). Then `node fabrica.mjs contato <film>`, then the gates in section 5. Review motion, not just stills: a 4 fps strip of the clip plus a fast low-resolution render.
10. **Preview at 30 fps** (`node fabrica.mjs previa <film>`). STOP: send the preview and wait for approval before the 60 fps final.
11. Hand to `critica-e-qualidade` (independent critics), then `entrega`.

### Core rules (the method)
- **Cut pinned to the word.** Scene cut = word start minus 2 frames (at 60 fps, 0.033 s). The eye needs two frames to read the new image.
- **Never change image mid-clause.** Cuts and caption swaps fall at clause starts or on a trigger word that opens one. Measure on the final `vo.wav`.
- **Words on screen** appear at most 1 frame before the audible onset, never earlier.
- **Turn effects with duration** (sweeps, blur-zoom, rings) sit in the pause between phrases, not on top of speech. The hard cut itself lands on the word.
- **Nothing still for more than 0.5 s.** No white flash unless intended (negative flash only at a color-world turn).
- **Prefer a hard cut to a dissolve.** Alternate scale (wide, close, detail) between neighbors.
- **Content shows what the line says.** Product UI only from real captures; mark placeholders as such.

## 5. Quality gates
Run from the repository root; `<f>` is the rendered preview MP4, `<film>` the film folder.

| Gate | Command | PASS | FAIL |
|---|---|---|---|
| G1 anchoring | render the contact sheet, read stderr: `node fabrica.mjs contato <film> 2>&1 \| grep -c "não encontrada"` | 0 lines | any line, or a literal second in the film code |
| G2 cut lead | list cuts with G6, compare to onsets in `assets/onsets.json` | each cut 1 to 3 frames before its word | cut after the word or more than 5 frames early |
| G3 no freeze | `ffmpeg -hide_banner -i <f> -vf "freezedetect=n=-60dB:d=0.5" -map 0:v -f null - 2>&1 \| grep -c freeze_start` | 0 | 1 or more |
| G4 no white flash | `ffmpeg -v error -i <f> -vf "signalstats,metadata=print:key=lavfi.signalstats.YAVG:file=-" -an -f null - \| awk -F= '/YAVG/ && $2>235{n++} END{print n+0}'` | 0 (or only the declared flash frames) | extra frames |
| G5 hook | `ffmpeg -hide_banner -i <f> -t 1.8 -vf "freezedetect=n=-60dB:d=0.5" -map 0:v -f null - 2>&1 \| grep -c freeze_start`; first strong cut from G6 | 0 freezes; first cut at or before 1.8 s; idea clear by 1.5 s | still start, or fade from black or logo first |
| G6 rhythm | `ffmpeg -hide_banner -i <f> -vf "scdet=t=10:s=1,metadata=print:file=-" -an -f null - 2>/dev/null \| grep scd.time` | shot count in the range of the piece type | outside range |
| G7 caption contrast | 3D: `node lib/3d/render.mjs --film <film> --contrast`; 2D: measure the worst 5% of the caption box | at least 4.5:1 | below |
| G8 safe zone | look at the contact sheet over the platform zones | nothing important in the bottom 380 px or the top strip; side margin at least 60 px; no cropped text | any |

Also required: all scores of the rubric at 8 or more, judged on motion (see `critica-e-qualidade`).

## Talking to the user
Say "vou prender cada corte e cada palavra da tela à palavra falada, para a imagem acompanhar a voz". Show the result as a short contact sheet and one sentence per scene, never the code. Ask for approval of the preview in terms of what they see ("o gancho prende nos primeiros dois segundos?").

## 6. Tools & scripts
- Run: `uv run ${CLAUDE_PLUGIN_ROOT}/scripts/vo_montar.py <film> voz/<id>/<take>.wav --tempo 1.0 --pausa-max 5` (word times to `vo.json`).
- Run: `uv run ${CLAUDE_PLUGIN_ROOT}/scripts/inicios.py <film>` (audible onsets, `assets/onsets.json`).
- Run: `node ${CLAUDE_PLUGIN_ROOT}/fabrica.mjs novo <id> "<Title>"` (new film from the template).
- Run: `node ${CLAUDE_PLUGIN_ROOT}/fabrica.mjs contato <film>` (contact sheet of a film), or `uv run ${CLAUDE_PLUGIN_ROOT}/scripts/folha_contato.py <file.mp4> --n 12 --de 0 --ate 4` (any MP4).
- Run: `node ${CLAUDE_PLUGIN_ROOT}/fabrica.mjs previa <film> [--de S --ate S]`, then `node ${CLAUDE_PLUGIN_ROOT}/fabrica.mjs final <film>`.
- Run: `node ${CLAUDE_PLUGIN_ROOT}/vendor/motion-reel/skills/motion-reel/scripts/render.mjs --film <film> --hits` (visual hit list, 2D). For 3D: `node ${CLAUDE_PLUGIN_ROOT}/lib/3d/render.mjs --film <film> --meta`.
- Helpers used inside the film: `${CLAUDE_PLUGIN_ROOT}/lib/cena.js` (`loadVO`, `wt`, `ph`, `headline`, `endCard`).

## 7. Close and CTA
- The CTA is spoken, written on screen, held, and the action is shown (tap, scan, arrow). Verb, channel, benefit.
- Spoken CTA and on-screen CTA match the campaign link or channel exactly.
- Hold the end card 2 to 3 s after the last word, with the camera still moving and a button that pulses. In 2D use `endCard()`; a brand sound after the CTA belongs to `som`.
- The end card sits inside the safe zone; the brand is recognizable in the first third and at the end.

## 8. Pitfalls
- Fixed seconds in code: a new voice breaks every scene. Use `wt()` only.
- Measuring on the raw take: every processing step shifts times by hundredths of a second.
- Using Whisper `t0` as the hit time: impacts arrive early. Use onsets.
- A transformation already 87% done before the hit: hold, then resolve in 2 frames on the onset.
- Judging from a contact sheet: a film can be a slide sequence that looks fine still. Look at motion.
- Many word replacements after the voice: change the script before the voice, not after.
- `wt: palavra não encontrada` means the script changed; update the word, do not ignore it.

## 9. References
- Method and timing rules: [docs/01](../../docs/01-metodo.md) (sections 1.5, 1.7, 1.10)
- Motion techniques and the render contract: [docs/06](../../docs/06-tecnicas-de-motion.md)
- Rubric, delivery spec, troubleshooting: [docs/08](../../docs/08-qualidade-e-solucao-de-problemas.md)
- [references/ritmo-por-tipo.md](references/ritmo-por-tipo.md)
- [references/viradas.md](references/viradas.md)
- [references/legenda-e-soco.md](references/legenda-e-soco.md)
- [references/gancho-e-camera.md](references/gancho-e-camera.md)
