---
name: comecar
description: First step of every Adwright job, written for non-programmers (business owners, social media, sales teams). Takes a short plain-language inventory (what you want, what you already have, accounts and integrations, machine and budget), detects the environment, the keys in .env and the available connectors by itself, proposes a free or paid path in one sentence and lists the next steps. Use at the start of any request such as "quero fazer um anúncio", "por onde começo", "o que eu preciso", "primeira vez aqui", "configura pra mim", "tenho ElevenLabs", "caminho grátis", or whenever the router (adwright) is called. Never asks for a key in the chat. Not for producing the film itself.
metadata:
  short-description: "Inventário em linguagem simples, detecção do ambiente, chaves e conectores, e proposta de caminho grátis ou pago. Use em "por onde começo", "primeira vez", "quero fazer um anúncio"."
---

# Começar (inventário para leigos)

## Purpose
Before anything is produced, find out in plain words what the person wants, what they already have, which accounts and tools are available and how much they want to spend. Then propose one path and go. Nobody should need to know what a terminal, a key or an MCP is.

## When to use / not use
- Use first, always, at the start of any job (the router `adwright` calls this skill before everything else).
- Skip the questions that the detection already answered, and skip the whole inventory only when a `criativos/<client>/inventario.md` from this week already exists (read it and confirm in one line).
- After the path is accepted, hand over to the skill that starts it: [adwright](../adwright/SKILL.md) assembles the sequence.

## Inputs
Detected by you, never asked:
- environment (Node, uv, ffmpeg, browser, WebGL, Whisper);
- keys present in `.env` (names only, never the value);
- tools and connectors available in this session (MCP): voice, image, ad accounts, Canva, Google Drive, CRM;
- files already in the folder: logo, `marca.json`, screens, reference videos, texts.
Asked, only what is still unknown, in one round and in plain words (see [references/inventario.md](references/inventario.md)).

## Workflow
1. **Detect the environment.** Run: `node ${CLAUDE_PLUGIN_ROOT}/fabrica.mjs verificar`. A line with a cross says what is missing and how to fix it; read it for the person in one sentence.
2. **Detect the keys, without showing any value.** Run: `grep -E '^[A-Z0-9_]+=.+' .env | cut -d= -f1` (it prints only the names, for example `ELEVENLABS_API_KEY`; if there is no `.env`, say "ainda não tem chaves", which is fine for the free path).
3. **Detect connectors and tools.** Look at the tools available in this session. Name what you found in plain words ("achei o Canva e o Google Drive conectados"). Table of what each one is worth: [references/conectores.md](references/conectores.md).
4. **Look at what is already in the folder**: logo, colors, screens, videos, texts. Run: `ls` on the project folder and on `criativos/` if it exists.
5. **Ask only the rest**, in one message with at most five short questions (see the four blocks below). Offer examples, never a blank form.
6. **Propose the path in one sentence**: free, paid, or mixed ([references/caminhos.md](references/caminhos.md)), with what each choice costs in money and in effort. Wait for a yes.
7. **List the next steps**, at most five lines, and say which ones will stop to ask for approval and why ("vou parar para você ouvir a voz antes de gastar tempo com a imagem").
8. **Save the inventory** in `criativos/<client>/inventario.md` (model: [references/inventario.md](references/inventario.md)) so nobody asks the same thing twice.

## The four blocks of the inventory
1. **O que você quer**: um anúncio, um vídeo para o feed, igual a um vídeo que você viu, vários de uma vez.
2. **O que você já tem**: logo, cores, fotos e telas do produto, vídeos de referência, textos, depoimentos.
3. **Contas e integrações**: ElevenLabs (voz), conta de anúncios (Meta, Google, TikTok), Canva, Google Drive, CRM. Detected first; only the rest is asked.
4. **Máquina e orçamento**: caminho grátis ou pago.

## Talking to the user
- Short sentences, no jargon. Say "voz", not "TTS"; "chave" only with "uma senha do serviço"; "pasta", not "diretório"; "rodar" only when needed.
- Never ask for a key in the chat. Teach: "abra o arquivo `.env` na pasta do projeto, cole a chave depois do sinal de igual e salve; eu não preciso ver". The step by step of each key is in `docs/03-trilha-gratuita.md` (section on keys); open it for the person only if they want it.
- Explain each approval point in one human sentence and say what happens if they say no.
- If something fails, say what it means for them ("a voz paga não vai funcionar") and what to do, not the error text.

## Quality gates
| Gate | PASS | FAIL | Command |
|---|---|---|---|
| Environment checked | `verificar` ran and every missing item was explained | not run | `node ${CLAUDE_PLUGIN_ROOT}/fabrica.mjs verificar` |
| No key shown | only names of keys printed, never values | a value appeared in the chat | step 2 |
| One path proposed | one sentence, free or paid, with cost | a menu of options | read the answer |
| Inventory saved | `criativos/<client>/inventario.md` exists | missing | `ls criativos/*/inventario.md` |

## Tools & scripts
- Run: `node ${CLAUDE_PLUGIN_ROOT}/fabrica.mjs verificar` (environment).
- Run: `grep -E '^[A-Z0-9_]+=.+' .env | cut -d= -f1` (names of the keys present, no values).
- Run: `node ${CLAUDE_PLUGIN_ROOT}/fabrica.mjs demo` (optional: the free demo from end to end, to show what is possible before choosing).
- Run: `node ${CLAUDE_PLUGIN_ROOT}/fabrica.mjs ajuda` (list of all commands).
- Model for the keys file: `${CLAUDE_PLUGIN_ROOT}/.env.example`. Briefing form for the next skill: `${CLAUDE_PLUGIN_ROOT}/templates/briefing.md`.

## Pitfalls
- Asking everything at once, or asking what the detection already knows.
- Asking the person to paste a key in the chat.
- Offering three paths: choose one and say why.
- Starting to produce before the "sim" on the path.
- Assuming the person has a paid account because the key exists: the key may be on a free plan; say that the free plan is not for paid ads.

## References
- [references/inventario.md](references/inventario.md): the questions in plain words and the file model.
- [references/caminhos.md](references/caminhos.md): free path, paid path, mixed, with what each one gives.
- [references/conectores.md](references/conectores.md): what each account or connector adds.
