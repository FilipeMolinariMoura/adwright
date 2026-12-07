<div align="center">

**English** · [Português (Brasil)](README.pt-BR.md)

<img src="assets/brand/readme-banner.png" width="100%" alt="Adwright: the AI creative factory">

**The AI creative factory.** Say what ad you want in plain words; Adwright writes, voices, builds, checks and delivers the vertical video.

[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Version 5.0.0](https://img.shields.io/badge/version-5.0.0-5B3DF5.svg)](CHANGELOG.md)
[![Claude Code plugin](https://img.shields.io/badge/Claude%20Code-plugin-D97757.svg)](.claude-plugin/plugin.json)
[![Claude.ai skills](https://img.shields.io/badge/Claude.ai-skills-D97757.svg)](scripts/skill_zip.mjs)
[![OpenAI Codex](https://img.shields.io/badge/OpenAI-Codex%20%26%20ChatGPT-10A37F.svg)](gpt/README.md)
[![CI](https://github.com/FilipeMolinariMoura/adwright/actions/workflows/ci.yml/badge.svg)](https://github.com/FilipeMolinariMoura/adwright/actions/workflows/ci.yml)

<img src="exemplos/divulgacao/preview/divulgacao.gif" width="300" alt="Vertical ad built with Adwright">

*Adwright* = a creative "wright" (a maker, like a playwright). In Portuguese: a fábrica de criativos com IA.

</div>

## Why

- **No jargon.** You talk, the agent asks three simple questions, picks the path and does the work.
- **Every frame is code, pinned to a spoken word.** Cuts, captions, effects and beats land on the audible start of the word, so a script change reflows the whole film.
- **Quality is measured, not guessed.** Numeric gates for voice, sound, screen and critique decide what ships.

## Use it anywhere

Pick your tool. In all of them you just ask for the ad in plain words.

| Where | How to install | Then |
|---|---|---|
| **Claude Code** (plugin) | `/plugin marketplace add FilipeMolinariMoura/adwright` then `/plugin install adwright@adwright` | Type `/adwright:comecar` or just ask for an ad |
| **Claude.ai** (skill zips) | Run `node scripts/skill_zip.mjs`. It writes `dist/skills-zip/<skill>.zip`. In Customize > Skills, upload the zips and turn them on | Ask for the ad in the chat; code steps need Claude Code or Codex on your computer |
| **OpenAI Codex** | `node fabrica.mjs skills --codex` links the skills into `~/.agents/skills`; restart Codex. The [`AGENTS.md`](AGENTS.md) at the root gives the rules | Ask for the ad in Codex |
| **ChatGPT** (custom GPT) | Follow [`gpt/README.md`](gpt/README.md): build the knowledge files and paste the instructions | The GPT plans, writes scripts and critiques; render runs in Claude Code or Codex |
| **Local clone** | `git clone https://github.com/FilipeMolinariMoura/adwright.git`, then `cd adwright`, `npm install`, `node fabrica.mjs verificar` | `node fabrica.mjs demo` for the free example |

## Just talk to it

You do not need to know what a terminal, a key or an MCP is. The [`comecar`](skills/comecar/SKILL.md) skill runs first: it detects your machine, the keys in `.env` (names only) and the connectors in the session, asks only what is still missing (what you want, what you have, which accounts you use, free or paid), proposes one path in one sentence and goes. It never asks for a key in the chat.

```text
You:      I want an ad for my coffee subscription.
Adwright: Nice. Three quick questions. What is the goal (first purchase?),
          what do you already have (logo, product photos?) and do you use
          ElevenLabs, Canva or an ads account? I already see Canva connected.
You:      First purchase. I have a logo and 3 photos. No ElevenLabs.
Adwright: Then I suggest the free path: free voice, 20 s, 9:16. I will stop
          twice: so you approve the script and so you hear the voice.
          Shall I go?
You:      Go.
```

### Slash commands (Claude Code)

| Command | What it does |
|---|---|
| `/adwright:comecar` | starts here: simple questions, detects machine, keys and connectors, proposes free or paid path |
| `/adwright:anuncio` | makes a new ad from an idea |
| `/adwright:igual` | makes an ad in the style of a video you saw, never copying brand or words |
| `/adwright:lote` | makes many videos from an approved model, changing one thing at a time |
| `/adwright:voz` | handles only the voice: directed script, tone samples, takes, score |
| `/adwright:revisar` | reviews a finished video with two independent critics and applies one correction round |
| `/adwright:entregar` | prepares and checks the final file: format, loudness, safe zones, package |

### Subagents

- [`construtor-de-filme`](agents/construtor-de-filme.md): builds one full film from the approved script and voice; never approves its own work.
- [`construtor-de-variacao`](agents/construtor-de-variacao.md): cheap executor that builds one variation, only inside its own folder and behind the render lock.
- [`critico-imagem`](agents/critico-imagem.md): independent image critic: realism, composition, typography, finish; scores 1 to 10.
- [`critico-som`](agents/critico-som.md): independent sound and editing critic: hook, rhythm, story without sound, CTA; scores 1 to 10.
- [`diretor-de-voz`](agents/diretor-de-voz.md): directs and measures the narration and picks two finalists for you to hear.

## Step-by-step guide

New here? Follow the steps in order. Each step opens and closes, so the page stays short. Commands run from the project folder.

<details>
<summary><b>1. Install</b></summary>

**You need:** Node.js 20 or newer, npm, FFmpeg, uv (runs the Python scripts), Chromium (installed by `npm install`) and Whisper (for word times). A video card with WebGL is good for 3D, but the 2D example runs without it.

**Install in one go (optional):** the scripts in [`instalar/`](instalar/) set up the tools for you: `instalar/macos.sh`, `instalar/linux.sh` or `instalar\windows.ps1`.

**Then check everything:**

```bash
npm install
node fabrica.mjs verificar
```

Each line shows a check mark (ok) or a cross (missing). The line with the cross says how to fix it. Fix it, then run `verificar` again. More cases are in [docs/08](docs/08-qualidade-e-solucao-de-problemas.md).

**Free path or paid path?**

| | Free path | Paid path |
|---|---|---|
| Voice | Kokoro, runs on your machine | ElevenLabs (studio voice, directed) or Fish Audio |
| Keys in `.env` | none | `ELEVENLABS_API_KEY`, `FISH_API_KEY` |
| Good for | learning, tests, drafts | ads you will run with paid media |

Start free. Get a key only when you want a voice with more emotion, or your own cloned voice. To use keys, copy [`.env.example`](.env.example) to `.env` and fill only what you will use. The `.env` never goes to git. Details: [docs/03](docs/03-trilha-gratuita.md) (free) and [docs/04](docs/04-trilha-paga.md) (paid).

</details>

<details>
<summary><b>2. Your first video in 10 minutes</b></summary>

```bash
node fabrica.mjs demo
```

This builds the 2D example from start to end: free voice, music, effects, mix and render. The first run is slow because it downloads the voice model (about 1 GB). The next runs are fast.

**Where the file is:** `entrega/previas/demo-previa.mp4` (30 fps preview).

**What to look at:**
- The first second: does something move right away?
- Words and scenes: does each one appear when the voice says it?
- Text: is it readable and away from the bottom of the screen?
- Sound: voice clear, music under it, nothing cut off at the end.

The sources of this video are in [`exemplos/demo/`](exemplos/demo/). You will edit files like these in step 6.

</details>

<details>
<summary><b>3. Your first ad with Claude Code</b></summary>

Install the skills once (`node fabrica.mjs skills`, or the plugin from Use it anywhere). Then open Claude Code in the project folder and ask in plain words. The `adwright` skill reads your intent and picks the path. Three examples, one per intention:

**New ad, no reference**

```text
Make a 20 second ad for my coffee subscription. Audience: people who work from home. Goal: first purchase. CTA: "Try your first box free".
```

**Same as a reference video**

```text
Make one like this video: ref/ad-1.mp4. Same rhythm and structure, but for my coffee subscription. Do not copy the words.
```

**Batch**

```text
I approved the coffee ad. Make 10 versions: 5 pains times 2 hooks.
```

**What the skill asks (one round only):** product and audience, goal and platform, duration, CTA, real screens/logo/colors, references, and who approves. If you are not sure, answer "you choose". It assumes 9:16, 1080x1920, 15 to 30 s, Brazilian Portuguese voice. The form is in [`templates/briefing.md`](templates/briefing.md).

**The 4 STOP points.** At each one the agent shows material and waits. Nothing moves on until you say ok.

| STOP | You receive | You answer |
|---|---|---|
| 1. Script | The script, scene by scene, with the hook | "ok", or what to change (words, order, CTA) |
| 2. Tone | 4 to 7 short voice samples (about 10 s), numbered | The number you like best, or "none, more energy / calmer" |
| 3. Style frames | Still images of the look, when the look is new | "ok", or what to change (colors, type, mood) |
| 4. Preview | The preview video (30 fps) | "ok" for the 60 fps final, or a list of fixes with the time of each one |

Before delivery two independent critics review the film. Nothing ships below 8 out of 10 in any criterion. More on the path: [skills/adwright/SKILL.md](skills/adwright/SKILL.md).

</details>

<details>
<summary><b>4. Make it like a reference video</b></summary>

1. Put the reference videos in a folder **outside git**, for example `criativos/<your-brand>/ref/` (the `criativos/` folder is ignored by git). A phone screen recording works. Cut the first frames if they show the end of the previous video.
2. Ask:

```text
Reverse-engineer these two videos in criativos/<your-brand>/ref/ and make a faithful clone for my product. Then a better version.
```

3. The `engenharia-reversa` skill turns each video into numbers: cuts, shot length, first word, words per minute, palette, sound. It writes a report per video. It then writes a script template, makes a clone, and compares it side by side with the reference.
4. **STOP:** you approve the clone before any variation.
5. The script gets a copy check: no run of 4 or more words equal to the reference.

Use references as a guide for structure and rhythm, not to copy words or images. Details: [skills/engenharia-reversa/SKILL.md](skills/engenharia-reversa/SKILL.md).

</details>

<details>
<summary><b>5. Voice</b></summary>

**Free:** Kokoro runs on your machine. No key, no cost. Fish Audio has a free model too (needs `FISH_API_KEY`).

**ElevenLabs:** more emotion and direction. Needs `ELEVENLABS_API_KEY` in `.env` and a paid plan for ads. Check your plan and credits with `node scripts/eleven.mjs conta`. To see what would be sent without spending anything, add `--dry-run`.

**Approve the tone (STOP 2):**
1. The agent generates 4 to 7 short samples of the hook and the CTA.
2. You listen and say the number you prefer. Do not ask for a description first: listen.
3. Only then does it generate the full voice, in 5 to 8 takes.
4. You get two finalists. You pick one by ear.

The machine filters, your ear approves. The score never replaces listening.

**What the score means** (0 to 100):

| Measure | Good |
|---|---|
| Score | 85 or more |
| Fidelity (the voice says what the script says) | 0.95 or more |
| Pronunciation | OK |
| Speed | 4.6 to 5.2 syllables per second |
| Pitch range | 13 to 16 semitones |

Below 85, the take is redone. Do not speed up the voice or cut pauses to fix it. Details: [skills/voz-dirigida/SKILL.md](skills/voz-dirigida/SKILL.md) and [docs/12](docs/12-voz-dirigida.md).

</details>

<details>
<summary><b>6. Adjust the film</b></summary>

Create a new film folder from the example:

```bash
node fabrica.mjs novo meu-anuncio "Meu anúncio"
```

It creates `criativos/meu-anuncio/`. These files matter most:

| File | What it holds |
|---|---|
| `film.json` | title, duration, formats, poster time |
| `film.js` | the scenes, in code: text, colors, motion |
| `roteiro.json` | the spoken lines |

**Change a text:** edit it in `film.js` (on-screen) or in `roteiro.json` (spoken). If you change a spoken word, redo the voice. If the film asks for a word that is no longer spoken, the render stops with `palavra "x" não encontrada`: update the word.

**Change a time:** scenes are tied to spoken words (`wt('word')`), not to fixed seconds. So a new voice reflows the film. To move a scene, change which word it is tied to, or the offset you pass to it. Change the total length in `film.json` (`duration`).

**Test only a piece.** Do not render the whole film for a small change:

```bash
node fabrica.mjs previa criativos/meu-anuncio --de 2 --ate 6
```

This renders seconds 2 to 6 only. The file gets `_2-6s` in its name. When it looks right, run the full preview:

```bash
node fabrica.mjs previa criativos/meu-anuncio
```

Other options: `--fps N`, `--saida FILE.mp4`, `--sem-audio` (reuse the audio you already have). See them all with `node fabrica.mjs ajuda`.

</details>

<details>
<summary><b>7. Sound and delivery</b></summary>

```bash
node fabrica.mjs audio criativos/meu-anuncio
node fabrica.mjs final criativos/meu-anuncio
node fabrica.mjs checar entrega/finais/meu-anuncio.mp4
```

- `audio` builds music, effects and the mix, at -14 LUFS. It writes `audio/mix.wav` in the film folder.
- `final` renders at 60 fps to `entrega/finais/`. It makes the audio first, unless you pass `--sem-audio`.
- `checar` measures the file.

**PASSA or FALHA.** `checar` prints one line per file. PASSA means every item is inside the limits. FALHA lists the reasons in parentheses (for example wrong size, wrong fps, loudness off). Fix the cause and render again. Always check the date of the file: a failed render leaves the old MP4.

| Item | Limit |
|---|---|
| Size | 1080x1920 (9:16) |
| Frames | 60 fps final, 30 fps preview |
| Video | H.264, yuv420p |
| Audio | AAC, -14 LUFS (plus or minus 1), true peak at most -1 dBTP |

**Safe zones.** The apps cover part of the screen with buttons and captions. Keep important things away from them:
- nothing important in the bottom 380 px or in the top strip;
- side margin of at least 60 px;
- no text cut at the edge.

To see it, run `node fabrica.mjs contato criativos/meu-anuncio`, which makes a contact sheet and a phone sheet in `out/`. For other formats (16:9, 720p copy for WhatsApp): [skills/entrega/references/formatos.md](skills/entrega/references/formatos.md).

</details>

<details>
<summary><b>8. Batch and variations: from 1 film to 10</b></summary>

Only start after the first film is approved.

1. Ask: "Make 10 versions of this ad: 5 pains times 2 hooks." Change **one thing at a time** (pain, niche, hook).
2. The agent writes one script per combination, with a readable id. It checks the copy against your references.
3. **STOP:** you approve a sample of 3 to 5 scripts. Then it writes the rest.
4. One folder per film: `node fabrica.mjs novo <id> "<title>"`. Each film writes only inside its own folder.
5. Heavy renders run one at a time, so they do not fight for the machine.
6. A sample (3 to 5 films) goes to the critics. A defect in the sample is a defect in the mold: fix the mold, then redo the films.
7. The finals go to `entrega/finais/`. Check them all with `node fabrica.mjs checar` on each file.

To make only technical variants of a finished film (dark theme, other voice), the skill uses `python3 scripts/variante.py`. Details: [skills/variacoes-em-lote/SKILL.md](skills/variacoes-em-lote/SKILL.md).

</details>

<details>
<summary><b>9. Common problems</b></summary>

Always start with `node fabrica.mjs verificar`. Full list: [docs/08](docs/08-qualidade-e-solucao-de-problemas.md#87-solução-de-problemas).

| Symptom | Cause | Fix |
|---|---|---|
| `ffmpeg` not found | FFmpeg not installed or not in PATH | macOS `brew install ffmpeg`; Ubuntu `sudo apt install ffmpeg`; Windows `winget install Gyan.FFmpeg`, then open a new terminal |
| `node`, `npm` or `uv` "not recognized" right after install | The terminal still has the old PATH | Close it and open a new one |
| `verificar` says WebGL unavailable | Chromium could not use the video card | Update the video driver. The 2D example still works |
| Linux: Chromium does not open | System libraries missing | `npx playwright install --with-deps chromium` |
| `espeak` error in the first voice | espeak-ng not found | macOS `brew install espeak-ng`; Ubuntu `sudo apt install espeak-ng` |
| First voice takes very long | uv is downloading Python and the voice model (about 1 GB) | Wait once. Next runs are fast |
| `whisper` not found | Speech recognizer not installed | Apple Silicon `uv tool install mlx-whisper`; others `uv tool install openai-whisper` |
| `vo.json: palavra "x" não encontrada` | The script changed, the film still asks for the old word | Update the word in the film |
| Scenes out of place after changing the voice | Times fixed in seconds | Tie them to words with `wt()` |
| The video ends before the final card | Old mix, shorter than the film | Redo the audio, then render |
| Render did not change the file | The command failed and the old MP4 stayed | Check the file date and the error message |
| Voice ends a statement going up, like a question | Long sentence, the voice "gets lost" | Break the sentence, or generate sentence by sentence |
| ElevenLabs format error | 192 kbps is not in your plan | Use `mp3_44100_128` |
| Quota ran out | Monthly limit | Check with `node scripts/eleven.mjs conta` before a batch |

</details>

<details>
<summary><b>10. Mini glossary</b></summary>

| Word | Meaning |
|---|---|
| **Mold** (molde) | A film or script structure you reuse to make many versions |
| **Preview** (prévia) | Fast version, 30 fps, to check the film before the final |
| **Final** | The finished file, 60 fps, ready to publish |
| **LUFS** | How loud the whole film is. The target is -14 LUFS, so platforms do not change your volume |
| **True peak (dBTP)** | The loudest instant. It must stay at or below -1 dBTP, or the sound distorts |
| **Safe zone** | The part of the screen free from app buttons and captions. Put what matters inside it |
| **STOP** | A pause where the agent shows material and waits for your ok |
| **Critique** (crítica) | A review by someone who did not build the film, with scores from 1 to 10. Minimum 8 |

</details>

## Gallery

| | | |
|---|---|---|
| <img src="exemplos/demo/preview/demo.gif" width="220" alt="demo"> | <img src="exemplos/divulgacao/preview/divulgacao.gif" width="220" alt="divulgacao"> | <img src="exemplos/bancada/preview/bancada.gif" width="220" alt="bancada"> |
| [`demo`](exemplos/demo/) 2D example, free voice, runs in minutes | [`divulgacao`](exemplos/divulgacao/) announcement film for the project | [`bancada`](exemplos/bancada/) photoreal 3D product film, 35 s, 60 fps |

## The 13 skills

| Skill | Front | What it does |
|---|---|---|
| [`comecar`](skills/comecar/SKILL.md) | first step | plain-language inventory for non-programmers, detects environment, keys and connectors, proposes the path |
| [`adwright`](skills/adwright/SKILL.md) | entry point | calls `comecar` first, reads the intent and assembles the path through the other skills |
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

Start with `adwright`; it reads the request and assembles the path.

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
@software{molinari_adwright_2026,
  author  = {Molinari, Filipe},
  title   = {Adwright},
  year    = {2026},
  version = {5.0.0},
  url     = {https://github.com/FilipeMolinariMoura/adwright}
}
```
