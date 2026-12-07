---
name: som
description: Sound design and mix for ads and organic videos, all synthesized in code: music bed tied to the turn and the CTA, effects tied to visual events, sidechain under the voice, de-esser, mix at -14 LUFS with true peak <= -1 dBTP, and measurements of the gaps and effects. Use when the user asks "faz a trilha", "efeitos sonoros", "mixagem", "-14 LUFS", "o som está baixo", "a música some", "efeito em cima da palavra", "sidechain", "de-esser", "trilha com IA", "mix para celular". Not for the narration itself (voz-dirigida) or the final file check (entrega).
metadata:
  short-description: "Trilha, efeitos e mixagem a -14 LUFS, com a música abaixando sob a voz. Use em "trilha", "efeitos sonoros", "mixa o áudio", "volume do vídeo"."
---

# Som

## Purpose
Build and mix everything that is not voice so that it is heard on a phone, lands on the right frame and never covers a word. Measure it; do not trust the ear alone.

## When to use / not use
- Use after the narration is timed (`vo.json`, `audio/vo.wav`) and the film has its list of events.
- Voice problems: [voz-dirigida](../voz-dirigida/SKILL.md). Visual events and cuts: [edicao](../edicao/SKILL.md). Delivery check and formats: [entrega](../entrega/SKILL.md).
- A person gives the final word, ideally on a phone.

## Inputs
- `<film>/vo.json` and `<film>/audio/vo.wav` (from `vo_montar.py`).
- The film's event list (`HITS`: instant, label, sound) and `trilha.json` (`dur`, `reveal`, `cta`, `hits`, `mood`).
- Mood: `tenso`, `corporativo`, `tech`, `energetico` or `suave`.
- Optional paid path: ElevenLabs Music (paid plan, check commercial terms).

## Workflow
1. **Find the audible onsets** of the words: `uv run scripts/inicios.py <film>` writes `assets/onsets.json`. Everything that must hit a word uses this audible start (Whisper `t0` plus about 0.10 s), not the transcript `t0` (it is 50 to 235 ms early).
2. **Treat the voice**: `uv run scripts/deesser.py <film> [--db 4.5]` lowers /s/ without moving the voice in time. A limiter is already in `vo_montar.py`.
3. **Music bed**: write `trilha.json` (2D by hand; 3D computes it with `node lib/3d/render.mjs --film <film> --meta`), then `uv run scripts/trilha.py <film> [--bpm auto] [--mood tech]`. The downbeat falls on the turn and, with `--bpm auto`, the CTA lands on a strong beat. It is a bed at -20 LUFS; loudness comes in the mix.
4. **Effects**: every visual event has a line `[instant, label, sound, opts]`; the instant is the same one that moves the picture. Palette: `node vendor/motion-reel/skills/motion-reel/scripts/sfx.mjs --list`. Run `sfx.mjs <film>` to write `audio/sfx.wav`.
5. **Mix** with the soft sidechain (below). 3D: `npm run audio -- <film>` does events, bed, effects and mix with these values. 2D: `scripts/finalizar.sh` does not pass them, so run `mix.mjs` yourself.
   ```bash
   node vendor/motion-reel/skills/motion-reel/scripts/mix.mjs <film> --no-mux \
     --music-db 2 --duck-threshold 0.08 --duck-ratio 3 --duck-attack 15 --duck-release 350
   ```
6. **Measure** (gates below). Fix the number that fails, remix. Changing the music needs no new picture render: remix and mux.
7. **Paid music (optional)**: `uv run scripts/trilha_eleven.py gerar <film> --tomadas 2`, listen, then `alinhar <film> <take.raw.wav>` (it measures the turn and the final hit and stretches each part without changing pitch; a warning means the energy jump is under 6 dB: try another take). Keep the chosen take; generation is not deterministic.
8. **STOP**: a person listens on a phone and approves.

## Quality gates
| Gate | PASS | FAIL | Command |
|---|---|---|---|
| Integrated loudness | -14 LUFS (+-1) | outside | `npm run checar -- <file.mp4>` |
| True peak | <= -1 dBTP | above | same |
| Bed audible on a phone | in the voice gaps, energy above 300 Hz is 10 to 15 LU under the voice | over 15 (vanishes) or under 10 | `python3 skills/som/scripts/medir_vaos.py <film> --passa-alta 300` |
| Bed in the gaps (full band) | 10 to 15 LU under the voice | outside | `medir_vaos.py <film>` |
| Effects audible | each at most 12 dB under the voice | weaker | `medir_vaos.py <film> --efeitos t1,t2,...` |
| Effects vs words | no strong effect on the stressed syllable; hits at the audible onset | covering a word | compare event times with `assets/onsets.json` |
| Voice level | similar across phrases and voices | large spread | `medir_vaos.py` prints the spread |
| Quiet before the turn | 150 to 250 ms of near silence | none | listen and read the waveform |
| Brand bell | after the CTA, not over it | on a word | event list |
| Film does not end with the voice | final chord, bed and a last gesture on the end card | cuts dry | listen |
Sidechain values: `--music-db 2 --duck-threshold 0.08 --duck-ratio 3 --duck-attack 15 --duck-release 350` (the defaults of `mix.mjs`, 0.02 / 6 / 12 / 280, duck hard and leave the bed 14 to 15 LU under the voice).

## Talking to the user
Say "vou criar a música e os efeitos e deixar tudo no volume certo para celular". Ask the person to listen on a phone and say "o texto fica claro?" and "algum som atrapalha?". Never talk about LUFS or dB with the person; say "volume padrão das redes".

## Tools & scripts
- Run: `uv run ${CLAUDE_PLUGIN_ROOT}/scripts/inicios.py <film>` (audible onsets of the words).
- Run: `uv run ${CLAUDE_PLUGIN_ROOT}/scripts/deesser.py <film> [--db 4.5]` (soften the /s/ of the voice).
- Run: `uv run ${CLAUDE_PLUGIN_ROOT}/scripts/trilha.py <film> [--bpm auto] [--mood tech]` (free synthesized music bed).
- Run (paid path): `uv run ${CLAUDE_PLUGIN_ROOT}/scripts/trilha_eleven.py gerar <film> --tomadas 2`, then `uv run ${CLAUDE_PLUGIN_ROOT}/scripts/trilha_eleven.py alinhar <film> <take.raw.wav>`.
- Run: `node ${CLAUDE_PLUGIN_ROOT}/vendor/motion-reel/skills/motion-reel/scripts/sfx.mjs <film>` (effects; `--list` shows the palette).
- Run: `node ${CLAUDE_PLUGIN_ROOT}/fabrica.mjs audio <film> --efeitos-sob-a-voz` (events, bed, effects lowered under the voice, and the mix at -14 LUFS; omit the flag to keep effects as they are).
- Run: `uv run ${CLAUDE_PLUGIN_ROOT}/scripts/efeitos_sob_a_voz.py <film> [--margem 14.5]` (only the lowering of the effects, if the audio already exists).
- Run: `python3 ${CLAUDE_PLUGIN_ROOT}/skills/som/scripts/medir_vaos.py <film> [--passa-alta 300] [--efeitos t,t]` (gaps and effects against the voice).
- Run: `node ${CLAUDE_PLUGIN_ROOT}/fabrica.mjs checar <file.mp4>` (loudness and peak of the final).

Keep the separate stems (`vo.wav`, `music.wav`, `sfx.wav`): they are what makes the measurements possible.

## Pitfalls
- The default sidechain ducks hard and releases slowly: the film sounds like voice over silence. Use the soft values.
- An effect 15 dB or more under the voice does not exist. A strong hit on top of a word hurts intelligibility: put it in the gaps or just after the word; under speech keep its peak near -8 dBFS.
- Sound lasts as long as the picture: a 0.65 s turn needs a 0.65 s whoosh. Several small slides in a row become one slide.
- Cuts: one light click on each. Impact on the audible start of the word, not on the transcript time.
- An old mix shorter than the film leaves the end card silent: remix before the render.
- If you change the music, anything that pulses on the beat (a button) follows the grid used in the render: re-render only that stretch.
- Everything in the kit is synthesized; recorded sounds (CC0 or your own) add matter.

## References
- [references/cadeia.md](references/cadeia.md): the chain, file formats, effect table, regras do som.
- [docs/13 Som](../../docs/13-som.md).
