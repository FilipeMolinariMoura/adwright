---
name: variacoes-em-lote
description: Turns one approved film or script template into N films with safeguards: one agent per film writing only to its own folder, a global lock so only one heavy render runs at a time, a folder check before every stage, copy check against the reference, one axis changed per variation, and critique by sample. Use when the user asks "lote de criativos", "faz 10 variações", "mesmo anúncio para outros nichos", "versão escura", "outra voz", "30 roteiros", "variações do criativo aprovado", "um agente por filme", "render em paralelo", "A/B de gancho", or when more than one film comes from the same mold. For writing the scripts use roteiro-e-copy; for a single film use fabrica.
metadata:
  short-description: "Transforma um filme aprovado em vários, um subagente por filme, com travas de pasta e de render. Use em "mais versões", "lote de anúncios", "variações do vídeo"."
---

# Variacoes em lote

## Purpose
Multiply an approved mold into many films without films overwriting each other, renders fighting for the GPU, or quality dropping with volume.

## When to use / not use
- Use only after the first film (the clone or the base ad) is approved by [critica-e-qualidade](../critica-e-qualidade/SKILL.md).
- Scripts per mold and axes: [roteiro-e-copy](../roteiro-e-copy/SKILL.md). Mold from a reference: [engenharia-reversa](../engenharia-reversa/SKILL.md).
- One film only: [adwright](../adwright/SKILL.md) routes it. Brand colors across films: [identidade-visual](../identidade-visual/SKILL.md).
- Final files and naming: [entrega](../entrega/SKILL.md).

## Inputs
- An approved base film folder and its script.
- The matrix: molds x axes (pain, niche, mechanism, hook scene) plus technical variations (theme, style, voice).
- Count, platform, deadline, budget for paid voice.

## Workflow
1. **Fix the matrix**: one axis changes per variation. The first film of each mold is a near-literal clone to calibrate. Write `roteiros.json` with one entry per combination and a readable `id` (for example `m1-padaria-fila`).
2. **Copy check** before any voice: `python3 scripts/conferir_copia.py roteiros.json refs/*.json`. No run of 4 or more words equal to a reference.
3. **STOP**: approve a sample of 3 to 5 scripts, then write the rest.
4. **Create one folder per film**: `node fabrica.mjs novo <id> "<title>"`, or for technical variants of a finished film `python3 scripts/variante.py <film> <suffix> [--tema escuro] [--estilo impacto] [--voz voz/<id>/<take>.wav]`.
5. **One subagent per film**: use the plugin's `construtor-de-variacao` (model sonnet, with the folder and render locks), with a closed brief ([references/brief-do-agente.md](references/brief-do-agente.md)): its folder, its script, the commands, the gates. It writes only inside its folder and never edits `lib/`, the base film or another film. Executor agents can run on a cheaper model; the orchestrator reviews by sample.
6. **Before every stage** run the folder check: `bash skills/variacoes-em-lote/scripts/confere-pasta.sh <film> [extra files]`. FAIL means the film points at another folder: fix before going on.
7. **Heavy render behind the global lock**: `bash skills/variacoes-em-lote/scripts/trava-render.sh node fabrica.mjs final <film>`. Light work (script, voice, onsets, mix) runs in parallel.
8. **Per-film gates**: voice score, sound and file gates (section 5). A film that fails goes back to its agent once.
9. **Critique by sample** (3 to 5 films, or one in five) with the `critico-imagem` and `critico-som` subagents, following [critica-e-qualidade](../critica-e-qualidade/SKILL.md). A defect found in the sample is a mold defect: fix the mold, regenerate the affected films, do not patch one by one.
10. **Collect** the finals in `entrega/finais/` and hand to [entrega](../entrega/SKILL.md).

## Quality gates
| Gate | PASS | FAIL | Command |
|---|---|---|---|
| Folder isolation | no reference to another film folder | any | `bash skills/variacoes-em-lote/scripts/confere-pasta.sh <film>` prints PASS |
| One heavy render at a time | one lock holder, the others wait | two renders at once | `trava-render.sh` around every final render |
| Copy | no 4-word run equal to a reference | any | `python3 scripts/conferir_copia.py roteiros.json refs/*.json` exits 0 |
| Voice | score 85 or more, fidelity >= 0.95, pronunciation OK, single take | below | see [voz-dirigida](../voz-dirigida/SKILL.md) |
| One axis per variation | the diff against the base touches one axis | several | compare `roteiros.json` entries |
| File | 1080x1920, fps, yuv420p, audio, -14 LUFS (+-1), true peak <= -1 dBTP | FAIL | `npm run checar -- entrega/finais/*.mp4` |
| Sample critique | every criterion 8 or more in the sample | any below | [critica-e-qualidade](../critica-e-qualidade/SKILL.md) |
| Count | every id in `roteiros.json` has a final file | missing | `ls entrega/finais` against the ids |

## Talking to the user
Say "vou fazer cada versão separada, mudando uma coisa por vez, e conferir uma amostra antes de seguir". Give the number of films and an honest estimate of time and, if any, of voice credits before starting. Show the batch as a simple table (versão, o que muda, status).

## Tools & scripts
- Run: `node ${CLAUDE_PLUGIN_ROOT}/fabrica.mjs novo <id> "<Title>"` (one folder per film).
- Run: `python3 ${CLAUDE_PLUGIN_ROOT}/scripts/variante.py <film> <suffix> [--tema escuro] [--estilo impacto] [--voz voz/<id>/<take>.wav]` (technical variant of a finished film).
- Run: `python3 ${CLAUDE_PLUGIN_ROOT}/scripts/conferir_copia.py roteiros.json refs/*.json [--n 4]` (copy check before any voice).
- Run: `uv run ${CLAUDE_PLUGIN_ROOT}/scripts/voz_lote.py roteiros.json <voice_id> <label> [--ids a,b] [--tomadas 2] [--minimo 85]` (voice batch).
- Run: `bash ${CLAUDE_PLUGIN_ROOT}/skills/variacoes-em-lote/scripts/confere-pasta.sh <film> [extra files]` (before every stage of a film).
- Run: `bash ${CLAUDE_PLUGIN_ROOT}/skills/variacoes-em-lote/scripts/trava-render.sh node ${CLAUDE_PLUGIN_ROOT}/fabrica.mjs final <film>` (heavy render behind the lock; env `FABRICA_TRAVA`, `FABRICA_ESPERA`).
- Run: `python3 ${CLAUDE_PLUGIN_ROOT}/scripts/util/pagina_aprovacao.py [roteiros.json] [saida.html]` (approval page).
- Run: `node ${CLAUDE_PLUGIN_ROOT}/fabrica.mjs checar <files.mp4>` (file check).
- Subagent per film: `construtor-de-variacao` (cheaper model, folder and render locks; see `${CLAUDE_PLUGIN_ROOT}/agents/`). Orchestrator reviews by sample with `critico-imagem` and `critico-som`.

Lock variables: `FABRICA_TRAVA` (lock folder), `FABRICA_ESPERA` (seconds between attempts, default 5). A dead holder's lock is rebuilt.

## Pitfalls
- A script that points at the base folder: the agent renders over the base film. Run the folder check before every stage, including scripts you wrote for the batch.
- Parallel final renders on one GPU stall or time out. Always behind the lock; test renders in parallel use 16 samples or fewer.
- `variante.py --voz` calls `vo_montar.py` with `--tempo 1.06 --pausa-max 0.5`, which speeds up and shortens pauses. For a final take, rerun `uv run scripts/vo_montar.py <film> <take.wav> --tempo 1.0 --pausa-max 5`.
- Changing two axes at once hides which one moved the result. One axis per variation.
- Patching a single film for a mold defect: the next film repeats it. Fix the mold and regenerate.
- Copy repeated across films inside the batch: run the copy check against the other scripts too, not only against the references.
- Invented testimonial, client count or result in a variation: every claim keeps its source field.
- Colors by variant: override in the copied film (`window.MARCA`), never in the shared `lib/marca.json` mid-batch.
- A fresh critic per film is expensive: critique by sample, measure all.

## References
- [references/brief-do-agente.md](references/brief-do-agente.md): the closed brief for each film's agent.
- [references/matriz.md](references/matriz.md): molds, axes and naming.
- [docs/15 Engenharia reversa](../../docs/15-engenharia-reversa.md), [docs/08 Qualidade](../../docs/08-qualidade-e-solucao-de-problemas.md).
