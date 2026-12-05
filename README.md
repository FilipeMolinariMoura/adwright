<div align="center">

**English** · [Português (Brasil)](README.pt-BR.md)

# Fábrica de Criativos

**Skills that turn one request into a finished vertical video ad: script, voice, image, edit, sound, critique and delivery, all in code.**

[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Version 4.0.0](https://img.shields.io/badge/version-4.0.0-FF6B4A.svg)](CHANGELOG.md)
[![Claude Code plugin](https://img.shields.io/badge/Claude%20Code-plugin-D97757.svg)](.claude-plugin/plugin.json)
[![CI](https://github.com/FilipeMolinariMoura/fabrica-de-criativos/actions/workflows/ci.yml/badge.svg)](https://github.com/FilipeMolinariMoura/fabrica-de-criativos/actions/workflows/ci.yml)

<img src="exemplos/divulgacao/preview/divulgacao.gif" width="300" alt="Vertical ad built with the library">

</div>

## Why

- **Every frame is code.** Each scene is a pure function of time, so a change in the script reflows the whole film.
- **Everything is pinned to a spoken word.** Cuts, captions, effects and beats land on the audible start of the word.
- **Quality is measured, not guessed.** Numeric gates for voice, sound, screen and critique decide what ships.

## Quickstart

**A. As a Claude Code plugin**

```text
/plugin marketplace add FilipeMolinariMoura/fabrica-de-criativos
/plugin install fabrica-de-criativos@fabrica-de-criativos
```

Then ask for an ad in plain words. The `fabrica` skill picks the path.

**B. From a clone**

```bash
git clone https://github.com/FilipeMolinariMoura/fabrica-de-criativos.git
cd fabrica-de-criativos
npm install
node fabrica.mjs verificar   # checks what is installed and what is missing
node fabrica.mjs demo        # end-to-end 2D example with the free voice
node fabrica.mjs skills      # installs the skills in your agent
```

## Gallery

| | | |
|---|---|---|
| <img src="exemplos/demo/preview/demo.gif" width="220" alt="demo"> | <img src="exemplos/divulgacao/preview/divulgacao.gif" width="220" alt="divulgacao"> | <img src="exemplos/bancada/preview/bancada.gif" width="220" alt="bancada"> |
| [`demo`](exemplos/demo/) 2D example, free voice, runs in minutes | [`divulgacao`](exemplos/divulgacao/) announcement film for the project | [`bancada`](exemplos/bancada/) photoreal 3D product film, 35 s, 60 fps |

## The 12 skills

| Skill | Front | What it does |
|---|---|---|
| [`fabrica`](skills/fabrica/SKILL.md) | entry point | reads the intent and assembles the path through the other skills |
| [`roteiro-e-copy`](skills/roteiro-e-copy/SKILL.md) | script | hook, structure, script batches, copy check against a reference |
| [`engenharia-reversa`](skills/engenharia-reversa/SKILL.md) | research | turns a reference ad into numbers, a template and a faithful clone, then a better version |
| [`voz-dirigida`](skills/voz-dirigida/SKILL.md) | voice | directed text, takes in batch, intonation ruler, score, pronunciation check |
| [`edicao`](skills/edicao/SKILL.md) | editing | cuts pinned to words, rhythm, captions, camera, hook |
| [`motion-2d`](skills/motion-2d/SKILL.md) | image | kinetic typography and canvas scenes |
| [`3d-fotorrealista`](skills/3d-fotorrealista/SKILL.md) | image | photoreal three.js films with path tracing |
| [`som`](skills/som/SKILL.md) | sound | music bed, effects, sidechain, mix at -14 LUFS |
| [`critica-e-qualidade`](skills/critica-e-qualidade/SKILL.md) | quality | independent critics, rubrics, meters, minimum score 8 |
| [`variacoes-em-lote`](skills/variacoes-em-lote/SKILL.md) | scale | one template to N films, with safeguards |
| [`identidade-visual`](skills/identidade-visual/SKILL.md) | brand | brand kit, tokens, components |
| [`entrega`](skills/entrega/SKILL.md) | delivery | platform formats, safe zones, final check |

## Recipes by intent

Start with `fabrica`; it reads the request and assembles the path.

| Intent | Sequence of skills |
|---|---|
| New ad, no reference | roteiro-e-copy, voz-dirigida, (identidade-visual if no brand kit), motion-2d or 3d-fotorrealista, edicao, som, critica-e-qualidade, entrega |
| "Same as this video" / clone | engenharia-reversa, roteiro-e-copy (template), voz-dirigida, motion-2d or 3d-fotorrealista, edicao, som, critica-e-qualidade, variacoes-em-lote, entrega |
| Batch of scripts (10, 30, 100) | roteiro-e-copy (templates x axes), engenharia-reversa if there are references, voz-dirigida (batch), variacoes-em-lote, critica-e-qualidade (by sample), entrega |
| Organic reels, UGC, testimonial, explainer | roteiro-e-copy, voz-dirigida, edicao, motion-2d, som, critica-e-qualidade, entrega |
| Launch film, product-photo look | roteiro-e-copy, identidade-visual, 3d-fotorrealista, edicao, som, critica-e-qualidade, entrega |
| Kinetic typography | roteiro-e-copy, voz-dirigida, motion-2d, edicao, som, critica-e-qualidade |
| Voice only | voz-dirigida |
| Music, effects or mix only | som, then critica-e-qualidade |
| Review a finished film | critica-e-qualidade |
| Brand kit, tokens, components | identidade-visual |
| More versions of an approved film | variacoes-em-lote, critica-e-qualidade (sample), entrega |
| Formats, safe zones, final check | entrega |

## How it works

Each step writes a file the next one reads, so any step can be redone alone. At every STOP the agent shows the material and waits for your ok.

```mermaid
flowchart LR
    A[Briefing] --> B[Script]
    B --> S1{{"STOP 1: script ok"}}
    S1 --> C[Voice]
    C --> S2{{"STOP 2: tone sample ok"}}
    S2 --> D[Image: 2D or 3D]
    D --> S3{{"STOP 3: style frames ok"}}
    S3 --> E[Editing]
    E --> F[Sound]
    F --> G[Critique]
    G --> S4{{"STOP 4: preview ok"}}
    S4 --> H[Delivery 60 fps]
```

## Quality gates

| Area | Threshold |
|---|---|
| Voice | 4.6 to 5.2 syllables/s; pitch range 13 to 16 semitones (p5 to p95); score at least 85, fidelity at least 0.95, pronunciation OK |
| Sound | -14 LUFS integrated, true peak <= -1 dBTP; effects at most 12 dB below the voice |
| Editing | every cut and on-screen word pinned to a spoken word; no static stretch over 0.5 s |
| Screen 9:16 | 1080x1920; nothing important in the bottom 380 px or the top strip; side margin at least 60 px |
| Critique | two independent critics; nothing ships below 8 in any criterion; one correction round per version |
| Copy | no run of 4 or more words equal to the reference |

Each skill lists its own gates with the command that measures them.

## Free path vs paid path

- **Free:** open-weight models, local voice, Chromium and FFmpeg, no subscription: [docs/03](docs/03-trilha-gratuita.md).
- **Paid:** optional studio voices and produced music: [docs/04](docs/04-trilha-paga.md).

## Docs

The full manual (in Portuguese) is in [docs/README.md](docs/README.md).

## Contributing

Issues and pull requests are welcome. Read [CONTRIBUTING.md](CONTRIBUTING.md) and the [Code of Conduct](CODE_OF_CONDUCT.md). To report a vulnerability, see [SECURITY.md](SECURITY.md).

## License

Code under [MIT](LICENSE); documentation under [LICENSE-docs.md](LICENSE-docs.md).

## Citation

See [CITATION.cff](CITATION.cff), or:

```bibtex
@software{molinari_fabrica_de_criativos_2026,
  author  = {Molinari, Filipe},
  title   = {Fábrica de Criativos},
  year    = {2026},
  version = {4.0.0},
  url     = {https://github.com/FilipeMolinariMoura/fabrica-de-criativos}
}
```
