---
name: roteiro-e-copy
description: Writes ad and organic-video scripts for voice: hook, 30-second structure, on-screen text, batches of scripts from templates x axes, and the copy check against a reference. Use when the user asks "escreve o roteiro", "roteiro de anúncio", "gancho", "copy do anúncio", "30 roteiros", "lote de roteiros", "reescreve este roteiro", "texto da tela", "CTA", or "confere se copiei a referência". Produces roteiros.json in the format of templates/roteiro.json and approves the text before any voice is generated. Not for voice generation (voz-dirigida) or for decomposing a reference video (engenharia-reversa).
metadata:
  short-description: "Escreve roteiros e copy de anúncio para voz: gancho, estrutura de 30 s, lotes e conferência de cópia. Use em "escreve o roteiro", "gancho", "30 roteiros"."
---

# Roteiro e copy

## Purpose
Write the text that the voice will read and every scene will attach to. The script decides most of the result; a word changed after the voice costs voice, timing and render.

## When to use / not use
- Use for a new script, a rewrite, a batch of scripts, on-screen text, CTA and the copy check.
- Reference video to decode first: use [engenharia-reversa](../engenharia-reversa/SKILL.md), then come back here with the template.
- Script approved and ready to speak: go to [voz-dirigida](../voz-dirigida/SKILL.md).

## Inputs
Ask (one round): product, audience, the pain, the offer, CTA and channel, duration, tone, any claim that needs a source, and the references if any.
Infer: 9:16, 15 to 30 s, Portuguese (Brazil), one idea per scene.
Never invent a number, testimonial, client count or result. Every claim needs a `fonte`.

## Workflow
1. **Confirm the scope**: one product or the whole brand.
2. **Choose the hook family** (see [references/ganchos.md](references/ganchos.md)): pain question, concrete number, before/after, counter-intuitive claim, "did you know", "still doing it the old way?", challenge to the viewer, verb sequence.
3. **Draft with the 30 s structure**: hook 0 to 3 s, problem 3 to 9 s, turn about 10 s (product enters), product in action 11 to 21 s, proof 21 to 25 s, CTA 25 to 30 s. Shorter ads compress the same blocks.
4. **Polish each sentence with three questions**: can it be filmed? does it state the benefit? does the voice have something to interpret? Swap negation for an image, spec for benefit; give the voice questions, colons and short sentences after a long one.
5. **Write for the voice** (rules below) and write the on-screen text separately (`tela`).
6. **Write the file** `roteiros.json` (model: `${CLAUDE_PLUGIN_ROOT}/templates/roteiro.json`): `id`, `titulo`, `falas` (clean text), `tela`, `fonte`. The directed text (`falas_dirigidas`) belongs to voz-dirigida.
7. **Batches**: build templates x axes (see [references/lote.md](references/lote.md)). The first script of each template is a near-literal clone, to calibrate production.
8. **Copy check** against every reference transcript (gate below).
9. **STOP**: show the script, wait for "ok". No voice before it.

## Writing for the voice
| Avoid | Prefer |
|---|---|
| Long sentence with commas | Sentences of 4 to 9 words; shorter only as a deliberate staccato or turn |
| Acronyms ("IA", "QR") | Spelled as spoken ("i-á"), checked with `scripts/voz_pronuncia.py` |
| "R$ 25 mil", "10s" | "vinte e cinco mil reais", "dez segundos" |
| Jargon | The word the audience uses |
| Three ideas in a scene | One idea per scene |
| Only statements | A question or a pause every three or four sentences |
Clean text and directed text are two fields; the approved script stays clean.

## On-screen text
Keyword, not the sentence. At most 5 words at a time, mixed case, one accent word. The hook sentence is written on frame 0 (for viewers without sound). Caption contrast >= 4.5:1.

## Quality gates
| Gate | PASS | FAIL | Command |
|---|---|---|---|
| Copy check | 0 spoken lines with 4+ consecutive words equal to a reference | any hit | `python3 scripts/conferir_copia.py roteiros.json refs/*.json` (exit 0 / 1) |
| Sentence length | no spoken sentence over 9 words | any | command below |
| Duration | 2.3 to 3.3 words/s of narration: 46 to 66 words for 20 s | outside | `python3 -c` below |
| Sources | every number and claim has `fonte` | one without | read the file |
| Approval | user said "ok" | not asked | STOP in step 9 |

```bash
python3 -c "
import json,sys
for c in json.load(open(sys.argv[1]))['criativos']:
    fr=[s for f in c['falas'] for s in f.replace('?','.').replace('!','.').split('.') if s.strip()]
    print(c['id'], 'palavras', sum(len(s.split()) for s in fr), 'frases >9:', [s.strip() for s in fr if len(s.split())>9])
" roteiros.json
```

The copy-check script accepts `--n <N>` (default 4), reads reference transcripts as `.json` (with a `text` field) or `.txt`, and exits 1 if anything repeats. Generic structure may stay; hooks, catchphrases and punch lines of the reference may not. Run it before the voice: a text swapped afterwards costs a new voice and a new edit.

## Talking to the user
Tell the person what you are doing in one line ("vou escrever o texto que a voz vai ler; você aprova antes de eu gastar qualquer coisa com voz"). Show the script as plain text, not JSON. Explain a rejected line ("essa frase é parecida demais com a do vídeo que você mandou") without naming scripts.

## Tools & scripts
- Run: `python3 ${CLAUDE_PLUGIN_ROOT}/scripts/conferir_copia.py <roteiros.json> <ref.json|ref.txt> [...] [--n 4]` (copy check; exit 0 passes, 1 fails).
- Acronym pronunciation is checked later by [voz-dirigida](../voz-dirigida/SKILL.md) (`${CLAUDE_PLUGIN_ROOT}/scripts/voz_pronuncia.py`); here only write acronyms as spoken.
- Model of the script file: `${CLAUDE_PLUGIN_ROOT}/templates/roteiro.json`. Briefing form: `${CLAUDE_PLUGIN_ROOT}/templates/briefing.md`.

## Pitfalls
- Two manual passes miss copied lines; only the script finds them all. Always run it.
- Claiming something about the video itself ("foi programado", "custa zero") that the video does not fulfil.
- Third-party brands without written authorization; AI-generated narration without checking the platform policy.
- Hook that is a logo or a fade from black: frame 0 must already be the finished image.
- Spec language ("padrão das redes") where a benefit ("pronto pra postar") belongs.
- All statements of the same length: monotone in any voice engine.

## References
- [references/ganchos.md](references/ganchos.md): hook families and the patterns of long-running ads.
- [references/lote.md](references/lote.md): templates x axes, naming, locks for batches.
- [docs/07 Roteiro e copy](../../docs/07-roteiro-e-copy.md), [docs/15 §15.6 e conferência de copy](../../docs/15-engenharia-reversa.md).
