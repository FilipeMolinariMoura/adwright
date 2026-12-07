---
name: adwright
description: Entry point and router of Adwright, the AI creative factory (a fábrica de criativos com IA). Always calls the comecar skill first, then reads the user's intent and assembles the path through the 13 skills (comecar, roteiro-e-copy, engenharia-reversa, voz-dirigida, edicao, motion-2d, 3d-fotorrealista, som, critica-e-qualidade, variacoes-em-lote, identidade-visual, entrega, plus this router). Use when the user asks "faz um anúncio", "cria um criativo", "faz um reels", "vídeo orgânico", "UGC", "depoimento", "vídeo de lançamento", "explicativo", "faz igual a este vídeo", "clona este anúncio", "lote de criativos", "identidade visual", or any request to produce a video ad or organic video in code and it is unclear which skill applies.
metadata:
  short-description: "Porta de entrada do Adwright: chama a comecar e monta o caminho do anúncio em vídeo. Use em "faz um anúncio", "cria um reels", "faz igual a este vídeo", "lote de criativos"."
---

# Adwright (router)

## Purpose
Turn any creative request into an ordered sequence of the library's skills, with the user's approval points marked. This skill produces nothing itself: it chooses the path, checks the inputs and hands off.

## When to use / not use
- Use at the start of any ad or organic-video job, or when the request mixes several fronts.
- Skip it when the user names one front exactly ("só a voz", "só a trilha", "revisa este filme"): go straight to that skill from the table below.

## Inputs
The skill [comecar](../comecar/SKILL.md) collects them (inventory in plain words, environment, keys and connectors detected by itself). The briefing form is `${CLAUDE_PLUGIN_ROOT}/templates/briefing.md`. What must be known before writing a line:
- product, audience and the pain it solves; what exactly is advertised (one product or the whole brand);
- goal and platform (ad, organic, launch, testimonial, explainer), format (9:16 default), duration;
- CTA and channel; real screens, logo, colors, fonts; references (videos to match), if any;
- who approves by ear and by eye.
Infer: 9:16, 1080x1920, 15 to 30 s, Portuguese (Brazil) voice, CTA as written by the user.

## Workflow
1. **Call [comecar](../comecar/SKILL.md) first, always**, even when the request looks clear. It does the inventory, detects the environment and proposes a free or paid path. Skip only if `criativos/<client>/inventario.md` is from this week.
2. **Classify the intent** with the table below. Say the chosen path to the user in one plain line ("vou fazer assim: roteiro, voz, imagem, som, revisão e entrega").
3. **Run the skills in order.** Each one writes a file that the next reads, so any step can be redone without redoing the rest.
4. **STOP points** (show the material, wait for the "ok"; explain each in one human sentence):
   - STOP 1: script approved (before any voice is generated);
   - STOP 2: tone sample approved by ear (before the full voice);
   - STOP 3: style frames approved (before building the film), when the look is new;
   - STOP 4: preview sent (before the 60 fps final).
5. **Critique before delivery**: always `critica-e-qualidade`; nothing ships below 8 in any criterion.
6. **Deliver the file as soon as it exists**; no long summary.

## Talking to the user
The person is not a programmer. Short sentences, no jargon, no error text pasted raw: say what it means and what you will do. Never ask for a key in the chat (teach the `.env`). Before spending money (paid voice, ad accounts), say the cost and wait for the "sim".

## Intent to path

| Intent | Sequence of skills |
|---|---|
| New ad, no reference ("faz um anúncio") | roteiro-e-copy, voz-dirigida, (identidade-visual if no brand kit), motion-2d or 3d-fotorrealista, edicao, som, critica-e-qualidade, entrega |
| "Igual a este vídeo" / clone | engenharia-reversa, roteiro-e-copy (template), voz-dirigida, motion-2d or 3d-fotorrealista, edicao, som, critica-e-qualidade, variacoes-em-lote, entrega |
| Batch of scripts (10, 30, 100) | roteiro-e-copy (templates x axes), engenharia-reversa if there are references, voz-dirigida (batch), variacoes-em-lote, critica-e-qualidade (by sample), entrega |
| Organic reels, UGC, testimonial, explainer | roteiro-e-copy, voz-dirigida, edicao, motion-2d, som, critica-e-qualidade, entrega |
| Launch film, product-photo look | roteiro-e-copy, identidade-visual, 3d-fotorrealista, edicao, som, critica-e-qualidade, entrega |
| Kinetic typography | roteiro-e-copy, voz-dirigida, motion-2d, edicao, som, critica-e-qualidade |
| Voice only ("a entonação está ruim") | voz-dirigida |
| Music, effects or mix only | som, then critica-e-qualidade |
| Review a finished film | critica-e-qualidade |
| Brand kit, tokens, components | identidade-visual |
| More versions of an approved film | variacoes-em-lote, critica-e-qualidade (sample), entrega |
| Formats, safe zones, final check | entrega |

## The 13 skills

| Skill | Front |
|---|---|
| [adwright](SKILL.md) | router (this one) |
| [comecar](../comecar/SKILL.md) | plain-language inventory, detection, free or paid path (always first) |
| [roteiro-e-copy](../roteiro-e-copy/SKILL.md) | hook, structure, script batches, copy check |
| [engenharia-reversa](../engenharia-reversa/SKILL.md) | reference to numbers, template, faithful clone, better version |
| [voz-dirigida](../voz-dirigida/SKILL.md) | directed text, takes, intonation ruler, score, pronunciation |
| [edicao](../edicao/SKILL.md) | cuts tied to words, rhythm, captions, camera, hook |
| [motion-2d](../motion-2d/SKILL.md) | kinetic typography and canvas scenes |
| [3d-fotorrealista](../3d-fotorrealista/SKILL.md) | three.js with path tracing |
| [som](../som/SKILL.md) | score, effects, -14 LUFS mix, sidechain |
| [critica-e-qualidade](../critica-e-qualidade/SKILL.md) | independent critics, rubrics, meters |
| [variacoes-em-lote](../variacoes-em-lote/SKILL.md) | one template to N films, with locks |
| [identidade-visual](../identidade-visual/SKILL.md) | brand kit, tokens, components |
| [entrega](../entrega/SKILL.md) | formats per platform, safe zones, final check |

## Quality gates
| Gate | Pass | Command |
|---|---|---|
| Environment ready | every line with a check mark | `node ${CLAUDE_PLUGIN_ROOT}/fabrica.mjs verificar` |
| Script approved | user said "ok" before voice generation | none (STOP 1) |
| Final file | PASS on 1080x1920, fps, yuv420p, audio, -14 LUFS (+-1), true peak <= -1 dBTP | `node ${CLAUDE_PLUGIN_ROOT}/fabrica.mjs checar entrega/finais/<file>.mp4` |
| Critique | every criterion >= 8, at most one correction round per version | see critica-e-qualidade |

Any FAIL sends the work back to the skill that owns the failing criterion.

## Rules that never break
- Nothing at a fixed second: every scene and word on screen is tied to a spoken word (`wt()` / `w()`).
- Voice is approved by ear. Never speed it up, shorten pauses or splice takes.
- Real product interface only, from real captures; logo from vector (SVG).
- Preview before final, always. One heavy render at a time, behind a global lock (a lock file you create; the repo ships none). Parallel agents test with few samples.
- Check the output file date after every render: a failed command leaves the old MP4.
- Client material (brief, brand, scripts, voice, films) lives in `criativos/<client>/`, outside git. Keys only in `.env`.
- Commits and PRs carry no AI attribution line.

## Tools & scripts
- Run: `node ${CLAUDE_PLUGIN_ROOT}/fabrica.mjs verificar` (environment; [comecar](../comecar/SKILL.md) already runs it).
- Run: `node ${CLAUDE_PLUGIN_ROOT}/fabrica.mjs novo <id> "<Title>"` (new film folder).
- Run: `node ${CLAUDE_PLUGIN_ROOT}/fabrica.mjs previa <film>` (preview), then `node ${CLAUDE_PLUGIN_ROOT}/fabrica.mjs final <film>` (final).
- Run: `node ${CLAUDE_PLUGIN_ROOT}/fabrica.mjs checar entrega/finais/<file>.mp4` (final check).
- Run: `node ${CLAUDE_PLUGIN_ROOT}/fabrica.mjs ajuda` (every command).
- Run: `node ${CLAUDE_PLUGIN_ROOT}/scripts/validar_skills.mjs` (maintainers: validates skills, commands and agents).

## Pitfalls
- Misreading the scope (one product or the whole brand) is the costliest error: confirm it before writing a line.
- Skipping comecar and the router and starting at the film: the voice and the script are cheaper to fix than the render.
- Running agents in parallel on heavy renders: they stall each other. Queue them.
- Letting the builder approve its own film: use two independent critics.

## References
- [references/etapas.md](references/etapas.md): the 10 method steps mapped to skills and gates.
- [Overview](../../docs/00-visao-geral.md), [Method in 10 steps](../../docs/01-metodo.md), [HANDOFF](../../HANDOFF.md).
