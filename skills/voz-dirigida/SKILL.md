---
name: voz-dirigida
description: Directs synthetic narration like a studio voice actor and measures its intonation against a ruler. Covers directed text, tone samples, full takes with seeds, batch voice generation with automatic best-take choice, the intonation ruler and score, acronym pronunciation checks, and assembling the narration in time. Use when the user asks "gera a narração", "a entonação está ruim", "a voz sobe no fim da frase", "dirige a voz", "tomadas de voz", "voz do anúncio", "ElevenLabs", "pronúncia da sigla", "nota da voz", or "narração de um lote". Free engines (Kokoro, Fish) follow the same process. Not for music or effects (som).
metadata:
  short-description: "Dirige e mede a narração: texto dirigido, amostras, tomadas, nota de entonação e pronúncia, grátis ou ElevenLabs. Use em "gera a narração", "entonação ruim", "voz do anúncio"."
---

# Voz dirigida

## Purpose
Get a narration with the right words and the right melody: direct the text, approve the tone in short samples, generate the whole script in single takes, filter by measurement and let a person approve by ear.

## When to use / not use
- Use after the script is approved ([roteiro-e-copy](../roteiro-e-copy/SKILL.md)).
- Use alone when a film already exists and only the voice is wrong.
- Music, effects, mix: [som](../som/SKILL.md). Cuts and captions tied to the words: [edicao](../edicao/SKILL.md).
- The machine filters, the ear approves. A perfect score never replaces listening.

## Inputs
- Approved `roteiros.json` (field `falas`; `falas_dirigidas` is created here).
- A `voice_id` the user is allowed to use (never a voice that imitates a real person without consent) and the license for commercial use. `ELEVENLABS_API_KEY` only in `.env` (see `.env.example`).
- Free path: Kokoro (local) or Fish Audio, same process, directed by punctuation.
- Infer: model `eleven_v4`, `language_code` `pt` (the script sends it), stability 0.5 (0.3 for more variation).

## Workflow
1. **Direct the text** (clean text and directed text are separate fields):
   `python3 scripts/voz_dirigir.py roteiros.json [--ids a,b] [--mostrar] [--sobrescrever]` writes `falas_dirigidas`. Rules in [references/texto-dirigido.md](references/texto-dirigido.md). Hand-written direction (`direcao_manual`) is kept unless `--forcar-manual`.
2. **Tone samples** (hook + CTA, about 10 s, 4 to 7 presets):
   `uv run scripts/voz_dirigida.py amostras <voice_id> <label> --id <id> --roteiros roteiros.json --presets v4-dirigida,v4-solta,v4-limpa`
   Add `--dry-run` first to see the requests without spending credits.
3. **STOP 2**: send the numbered files, ask which number. Do not describe the samples first.
4. **Full take(s)** in one generation so the intonation crosses sentences, 5 to 8 takes with different seeds (take n uses seed + n - 1):
   `uv run scripts/voz_dirigida.py bloco <id> <voice_id> <label> --modelo eleven_v4 --estabilidade 0.3 --tomadas 5 --roteiros roteiros.json`
   Two voices: `dialogo`; join parts of different voices with `juntar` (only for different voices, never to splice takes of one voice).
5. **Transcribe with word times, then measure**:
   ```bash
   mlx_whisper take.wav --model mlx-community/whisper-large-v3-turbo --language pt --word-timestamps True --output-format json --output-dir palavras
   uv run --with numpy --with praat-parselmouth python scripts/voz_regua.py take.wav palavras/take.json --saida take.regua.json
   python3 scripts/voz_nota.py voz/<id>/*.regua.json
   uv run scripts/voz_avaliar.py voz/<id>
   uv run --with numpy --with praat-parselmouth python scripts/voz_pronuncia.py take.wav palavras/take.json
   ```
6. **Batch** (many scripts): `uv run scripts/voz_lote.py roteiros.json <voice_id> <label> [--ids a,b|all] [--tomadas 2] [--modelo eleven_v4] [--estabilidade 0.3] [--minimo 85]` runs steps 4 and 5 per script, keeps only takes with fidelity >= 0.95 and correct pronunciation, writes `voz/<id>/escolha.json` and marks `refazer` below the minimum. Existing takes are not regenerated.
7. **Two finalists** to the user (not one, not five). **STOP 3**: ear approval.
8. **Assemble in time** without touching the performance:
   `uv run scripts/vo_montar.py <film> voz/<id>/<take>.wav --tempo 1.0 --pausa-max 5`
   The defaults (`--tempo 1.07`, `--pausa-max 0.55`) speed up and shorten pauses: do not use them. This writes `audio/vo.wav` and `vo.json` (word times). Then [edicao](../edicao/SKILL.md) ties everything to the words.

## Quality gates
Measured by `voz_regua.py` and scored by `voz_nota.py`.
| Gate | PASS | FAIL |
|---|---|---|
| Speed | 4.6 to 5.2 syllables/s | outside |
| Pitch range (p5 to p95) | 13 to 16 semitones | outside (above the ceiling weighs half of below the floor) |
| Pitch deviation | 4.0 to 4.8 st | outside |
| Statements | all end falling; none rises | any rising statement |
| Sentence pause | 0.10 to 0.35 s | outside, or any above 0.6 s |
| Comma pause | 0.12 to 0.25 s | outside |
| List-item pause | 170 to 360 ms | glued items |
| Score | >= 85 | below: regenerate once |
| Fidelity (`voz_avaliar.py`) | >= 0.95 | below |
| Pronunciation (`voz_pronuncia.py`) | exit 0 | exit 1 |
| Ear | a person approved | not asked |
Questions "o que, quem, como, quanto" fall like statements; only yes/no questions rise. Last word falls 4 to 12 st; more sounds theatrical.

## Hard rules
- Single take. Never speed up, shorten a pause or splice takes: the film adjusts to the speech.
- Acronyms are written as spoken ("IA" becomes "i-á") in the directed text; the screen keeps the normal spelling. Check with `voz_pronuncia.py`.
- `[short pause]` between list items, never `[rushed]` (it glues the items).
- Whole script in one call (v3/v4 get unstable below about 250 characters).
- Do not store audio in git (`voz/`, `*.wav`, `*.mp3` are ignored).

## Talking to the user
Say "vou gerar a voz em poucas tomadas e medir a melodia; quem decide é o seu ouvido". Send the files numbered and ask "qual número?", without describing them first. Before a paid generation say the cost in plain terms and wait for the "sim". Never ask for the key in the chat.

## Tools & scripts
- Run: `python3 ${CLAUDE_PLUGIN_ROOT}/scripts/voz_dirigir.py <roteiros.json> [--ids a,b] [--mostrar]` (directed text).
- Run: `uv run ${CLAUDE_PLUGIN_ROOT}/scripts/voz_dirigida.py amostras <voice_id> <label> --id <id> --roteiros roteiros.json --presets v4-dirigida,v4-solta,v4-limpa --dry-run` (see the requests without spending; remove `--dry-run` to generate samples).
- Run: `uv run ${CLAUDE_PLUGIN_ROOT}/scripts/voz_dirigida.py bloco <id> <voice_id> <label> --modelo eleven_v4 --estabilidade 0.3 --tomadas 5 --roteiros roteiros.json` (full takes). Also `dialogo` and `juntar` (same script, `--help`).
- Run: `uv run ${CLAUDE_PLUGIN_ROOT}/scripts/voz_lote.py roteiros.json <voice_id> <label> [--ids a,b|all] [--tomadas 2] [--minimo 85]` (batch, with ruler, score and pronunciation).
- Run: `uv run --with numpy --with praat-parselmouth python ${CLAUDE_PLUGIN_ROOT}/scripts/voz_regua.py <take.wav> <palavras/take.json> --saida <take.regua.json>` (ruler), then `python3 ${CLAUDE_PLUGIN_ROOT}/scripts/voz_nota.py voz/<id>/*.regua.json` (score).
- Run: `uv run ${CLAUDE_PLUGIN_ROOT}/scripts/voz_avaliar.py voz/<id>` (blind filter).
- Run: `uv run --with numpy --with praat-parselmouth python ${CLAUDE_PLUGIN_ROOT}/scripts/voz_pronuncia.py <take.wav> <palavras/take.json>` (pronunciation).
- Run: `uv run ${CLAUDE_PLUGIN_ROOT}/scripts/voz_por_frase.py <id> <voice_id> <label> [--motor fish|eleven]` (sentence by sentence).
- Run (free path): `uv run ${CLAUDE_PLUGIN_ROOT}/scripts/voz_kokoro.py <id|all> <voz>`.
- Run: `uv run ${CLAUDE_PLUGIN_ROOT}/scripts/vo_montar.py <film> voz/<id>/<take>.wav --tempo 1.0 --pausa-max 5` (time the narration; never the default speed-up).
- Run: `node ${CLAUDE_PLUGIN_ROOT}/scripts/eleven.mjs conta` (paid path: plan and credits).

## Pitfalls
- Statement ends rising: break the sentence or generate sentence by sentence (`voz_por_frase.py`).
- Portuguese with English melody: force `language_code: pt`, direct with tags, prefer a native voice.
- Acronym at the end of the sentence loses its last letter in v3: write it as spoken or end the text with one more word and cut in the silence.
- The blind filter writes the right word even when the voice says it wrong: that is why pronunciation is measured acoustically.
- Question-and-answer scripts: all-caps on every short sentence flattens the melody; write the direction by hand, one emphasis per two or three sentences.
- A clone sample recorded calm and slow generates a calm, slow ad: record 1 to 2 minutes in the style of the ad.
- Cost: about 350 characters per 20 s variation (1 credit per character on v3); sum `voz/caracteres.log` before a batch.

## References
- [references/texto-dirigido.md](references/texto-dirigido.md): tags, emphasis, presets, example.
- [references/regua.md](references/regua.md): the ruler, the order of levers, A/B test.
- [references/pronuncia.md](references/pronuncia.md): acronyms and checker traps.
- [docs/12 Voz dirigida](../../docs/12-voz-dirigida.md), [docs/17 Entonação](../../docs/17-entonacao.md).
