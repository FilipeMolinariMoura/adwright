# Adwright, a fábrica de criativos com IA

Instruções para agentes de código (OpenAI Codex e outros que leem AGENTS.md). Claude Code usa as skills e o plugin em `.claude-plugin/`.

## O que é
Kit para produzir anúncios e vídeos verticais (9:16) com IA e código: filmes 3D fotorrealistas (three.js) ou motion 2D (canvas), renderizados quadro a quadro; narração grátis (Kokoro, Fish Audio) ou dirigida (ElevenLabs); trilha e efeitos sintetizados; mixagem em -14 LUFS. O público é leigo (dono de negócio, social media, equipe comercial): a pessoa pede em português comum e você faz.

## Regra de ouro para leigos
Antes de produzir, faça SEMPRE um inventário curto, em linguagem simples:
1. O que você quer: um anúncio, um vídeo para o feed, igual a um vídeo que você viu, vários de uma vez.
2. O que você já tem: logo, cores, fotos e telas do produto, vídeos de referência, textos, depoimentos.
3. Contas e integrações: ElevenLabs (voz), conta de anúncios (Meta/Google/TikTok), Canva, Google Drive, CRM e conectores MCP da sessão. Detecte sozinho o que conseguir (`node fabrica.mjs verificar`, chaves presentes em `.env` sem mostrar o valor, ferramentas disponíveis) e pergunte só o resto.
4. Máquina e orçamento: caminho grátis ou pago.
Depois proponha o caminho em uma frase e siga. Nunca peça chave no chat: ensine a pôr no `.env`. Explique cada ponto de aprovação sem jargão.

## Como rodar
Requer Node 20 ou mais novo.
- `npm install` uma vez; depois `node fabrica.mjs verificar` confere o ambiente (ffmpeg, Python, Chromium etc.) e diz o que falta.
- `node fabrica.mjs ajuda` lista todos os comandos.

## Comandos (confira com `node fabrica.mjs ajuda`)
- `node fabrica.mjs verificar`: confere o ambiente.
- `node fabrica.mjs demo`: renderiza o exemplo.
- `node fabrica.mjs novo <pasta> "Título"`: cria um filme novo.
- `node fabrica.mjs previa <pasta>`: áudio + prévia (30 fps).
- `node fabrica.mjs final <pasta>`: áudio + final (60 fps).
- `node fabrica.mjs audio <pasta>`: só o áudio (trilha, efeitos, mixagem).
- `node fabrica.mjs contato <pasta>`: folha de contato para crítica visual.
- `node fabrica.mjs checar <arquivo.mp4>`: confere resolução, fps, áudio, loudness e pico (PASSA ou FALHA).
- `node fabrica.mjs skills [--codex] [--listar]`: liga as skills ao Claude Code (padrão) ou ao Codex (`--codex`, em `~/.agents/skills`).
- Voz, referência e texto: `python3 scripts/voz_dirigir.py`, `uv run scripts/voz_lote.py`, `scripts/voz_kokoro.py` (grátis), `scripts/voz_dirigida.py` e `scripts/eleven.mjs` (ElevenLabs), `uv run scripts/engenharia_reversa.py <videos> --saida ...`, `scripts/conferir_copia.py`.
- Testes do repositório: `npm run check`, `npm run validar`, `npm run testar`.

## Mapa das skills
As skills ficam em `skills/<nome>/SKILL.md` (formato Agent Skills: frontmatter `name` e `description`, referências em `references/`). Leia o SKILL.md da skill que o pedido toca antes de agir. `node fabrica.mjs skills --listar` mostra o mapa atual. Temas: entrada e roteamento, roteiro e copy, engenharia reversa de vídeo de referência, voz dirigida, edição, motion 2D, 3D fotorrealista, som, crítica e qualidade, variações em lote, identidade visual e entrega.

## Regras de trabalho
- Chame as ferramentas do repositório; não apenas cite. Confira cada comando e flag no código antes de afirmar.
- Segredos ficam em `.env` (fora do git). Nunca imprima ou peça o valor de uma chave.
- Saídas (`out/`, `entrega/`, `voz/`, `dist/`) não vão para o git.
- Conteúdo do repositório é global: sem nome de cliente real, caminho pessoal ou dado de teste.
- Para lote, um subagente por filme quando o agente suportar, com trava de render.
