---
name: critica-e-qualidade
description: Independent quality control for ad and organic videos: two critics who did not build the film (image; editing plus sound), a 1-to-10 rubric with a minimum of 8 in every criterion, measurements instead of impressions, numeric fixes, and at most one correction round per version. Use when the user asks "critica este vídeo", "avalia o criativo", "está bom para ir ao ar?", "dá uma nota", "revisa o filme", "o que melhorar", "parece barato", "crítico independente", "rubrica", "checar qualidade", or when a film is finished and must be approved before delivery. For fixing the film use the skill of the failing front (edicao, som, voz-dirigida, motion-2d, 3d-fotorrealista); for the final file check use entrega.
metadata:
  short-description: "Revisão independente com dois críticos (imagem e som), nota de 1 a 10 e correções numéricas. Use em "revisa este vídeo", "está bom?", "nota do filme"."
---

# Critica e qualidade

## Purpose
The builder never approves their own work. Independent critics score the film against a fixed rubric, back every score with a measurement, and return fixes as numbers. Nothing ships below 8 in any criterion.

## When to use / not use
- Use on every finished preview before [entrega](../entrega/SKILL.md), and on a sample of each batch from [variacoes-em-lote](../variacoes-em-lote/SKILL.md).
- Fixing: image in [motion-2d](../motion-2d/SKILL.md) or [3d-fotorrealista](../3d-fotorrealista/SKILL.md), cuts in [edicao](../edicao/SKILL.md), mix in [som](../som/SKILL.md), voice in [voz-dirigida](../voz-dirigida/SKILL.md).
- Not for the file format check (resolution, fps, loudness gate): that is [entrega](../entrega/SKILL.md).

## Inputs
- The preview MP4 and its film folder (`<film>`).
- Script and reference (if any), brand kit, target platform.
- Never give the critic the construction history or your opinion of the film.

## Workflow
1. **Builder rounds** (layer 1): the builder fixes gross errors first: unreadable shot, caption over the subject, empty frame. This does not count as approval.
2. **Measure** before asking for opinions (section 5 and [references/medidas.md](references/medidas.md)). Attach the numbers to the critic's material.
3. **Contact sheet**: `uv run scripts/folha_contato.py <preview.mp4> --n 12`. The critic reads it as a feed, muted, then watches the film with sound.
4. **Open two fresh subagents**, one per specialty, that do not read each other (the plugin ships them: `critico-imagem` and `critico-som`; call each with the Agent tool, never in the same context as the builder):
   - image critic: realism, composition, typography, finish, consistency;
   - editing and sound critic: hook, rhythm, movement, story without sound, CTA, voice clarity, sound design.
   Give them the preview, the contact sheet, the script, the rubric ([references/rubrica.md](references/rubrica.md)) and the measurements. Ask for numbers and fixes only, "do not praise". Brief template: [references/brief-do-critico.md](references/brief-do-critico.md).
5. **Fill the sheet** `templates/critica.md` (one per round, kept with the film).
6. **Correct once**: apply the numeric fixes in one round, re-measure, send the new version to the same critics. They answer item by item.
7. **After one round**, any criterion still under 8 gets a direct adjustment by the orchestrator or is accepted with a written note in the sheet (reason and score). No third round.
8. **STOP**: a person watches the final version on a phone. Layer 3 is theirs: does the voice convince, does the film sell.

Batches: critique by sample (3 to 5 films, or one in five) and run only the measurements on the rest.

## Quality gates
| Gate | PASS | FAIL | Command |
|---|---|---|---|
| Every rubric criterion | 8 or more, both critics | any below 8 without a written note | `templates/critica.md` |
| Critic independence | fresh agents, no construction history, do not read each other | shared context | process |
| Hook | first action at or before 0.5 s, idea clear by 1.5 s | still start | `ffmpeg -hide_banner -i <f> -t 1.8 -vf "freezedetect=n=-60dB:d=0.5" -map 0:v -f null - 2>&1 \| grep -c freeze_start` returns 0 |
| No freeze | no stretch still for 0.5 s | any | same filter over the whole film |
| Caption contrast | at least 4.5:1 in the worst 5% of the box | below | 3D: `node lib/3d/render.mjs --film <film> --contrast` |
| Loudness and peak | -14 LUFS (+-1), true peak <= -1 dBTP | outside | `npm run checar -- <f>` |
| Bed in the gaps | 10 to 15 LU under the voice | outside | `python3 skills/som/scripts/medir_vaos.py <film> --passa-alta 300` |
| Effects vs voice | each at most 12 dB under the voice, none on a stressed syllable | weaker, or on a word | `medir_vaos.py <film> --efeitos t1,t2` |
| Voice score | 85 or more, fidelity >= 0.95, pronunciation OK | below | see [voz-dirigida](../voz-dirigida/SKILL.md) |
| Fixes | each fix is a number or a command | "improve the rhythm" | review of the critic's report |
| Rounds | one correction round per version | more | sheet |

## Talking to the user
Say "dois revisores que não participaram da criação vão olhar o filme, um para a imagem e outro para o som; se algo ficar abaixo de 8, eu corrijo uma vez". Show the person only the final scores and the fixes made, in plain words. The last look, on the phone, is theirs.

## Tools & scripts
- Run: `node ${CLAUDE_PLUGIN_ROOT}/fabrica.mjs contato <film>` (contact sheet and phone sheet of a film), or `uv run ${CLAUDE_PLUGIN_ROOT}/scripts/folha_contato.py <preview.mp4> --n 12` (any MP4).
- Run: `node ${CLAUDE_PLUGIN_ROOT}/fabrica.mjs checar <file.mp4>` (resolution, fps, audio, loudness, peak).
- Run: `node ${CLAUDE_PLUGIN_ROOT}/lib/3d/render.mjs --film <film> --contrast` (caption contrast, 3D).
- Run: `python3 ${CLAUDE_PLUGIN_ROOT}/skills/som/scripts/medir_vaos.py <film> [--passa-alta 300] [--efeitos t,t]` (gaps and effects against the voice).
- Run: `python3 ${CLAUDE_PLUGIN_ROOT}/scripts/voz_nota.py voz/<id>/*.regua.json` (voice score).
- Run: `python3 ${CLAUDE_PLUGIN_ROOT}/scripts/conferir_copia.py <roteiros.json> refs/*.json` (copy check).
- Subagents to open (independent, fresh): `critico-imagem` and `critico-som` (see `${CLAUDE_PLUGIN_ROOT}/agents/`). Never let the builder score its own film.
- Critique sheet: `${CLAUDE_PLUGIN_ROOT}/templates/critica.md`.

## Pitfalls
- The builder as the only judge: they see what they meant, not what is on screen. Always a fresh critic.
- One agent doing both specialties is shallow in both. Split image from editing and sound.
- Feeding the critic your conclusions ("shot 3 looks good") anchors the result. Give material and the rubric.
- Vague fixes ("more premium") cannot be applied. Demand "move the subject 170 px down" or "bed 12 LU under the voice".
- Judging motion from a still contact sheet. Watch it moving; a folder of frames hides stalls.
- Endless rounds. One round, then direct adjustment or a written exception.
- Praise lists. End the brief with "do not praise: list only what to change".
- Scoring without measuring: every score on loudness, contrast or timing comes with its number.
- Critics reading each other converge on the same opinion. Keep them apart.

## References
- [references/rubrica.md](references/rubrica.md): the rubric, scale and exit criterion.
- [references/medidas.md](references/medidas.md): what each critic measures and the limits.
- [references/brief-do-critico.md](references/brief-do-critico.md): the request text for the critics.
- [docs/08 Qualidade e solução de problemas](../../docs/08-qualidade-e-solucao-de-problemas.md).
