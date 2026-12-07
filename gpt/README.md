# Adwright como GPT personalizado (ChatGPT)

O GPT conversa, escreve roteiro, dirige voz, planeja e critica. Ele não roda código: render, voz e som rodam no computador da pessoa, num agente de código (Claude Code ou OpenAI Codex). As instruções já dizem isso ao GPT.

## Passo a passo
1. Gere os arquivos de conhecimento: `node gpt/scripts/gpt_pacote.mjs`. Saída em `dist/gpt-knowledge/` (um arquivo por skill mais `00-indice.md`, no máximo 20). O script confere os limites e imprime tamanhos.
2. No ChatGPT, abra Explorar GPTs > Criar > aba Configurar. Criar GPT exige plano e permissão que permitam (contas pessoais gratuitas não criam).
3. Nome: Adwright. Descrição: "A fábrica de criativos com IA: anúncios e vídeos verticais a partir de uma conversa."
4. Instruções: cole o conteúdo de `gpt/instructions.md` (cerca de 4 mil caracteres; o limite adotado é 8000).
5. Conversation starters: cole as linhas de `gpt/conversation-starters.md`.
6. Conhecimento: envie todos os arquivos de `dist/gpt-knowledge/` (até 20 arquivos, até 512 MB cada).
7. Capacidades: deixe a busca na web ligada se quiser; Code Interpreter é opcional. Não adicione Actions (veja abaixo).
8. Salve e escolha quem pode usar (só você, link ou workspace). Teste com o primeiro starter e confira se ele faz o inventário antes de produzir.

Quando o repositório mudar (skills novas), rode o passo 1 de novo e troque os arquivos de conhecimento.

## Limites e fontes oficiais
- Até 20 arquivos de conhecimento por GPT: https://help.openai.com/en/articles/8555545-file-uploads-faq
- Documentos até 512 MB e 2 milhões de tokens por arquivo de texto (mesma página); criação do GPT: https://help.openai.com/en/articles/8554397-creating-a-gpt
- Limite de caracteres das instruções: a ajuda oficial não publica o número. Relatos de usuários citam 8000, por isso `instructions.md` fica abaixo disso.

## Actions, apps e plugins
- Actions (https://developers.openai.com/api/docs/actions/introduction) chamam uma API externa que você descreve e hospeda. O Adwright não tem servidor, então não há Action; um GPT usa apps ou Actions, nunca os dois ao mesmo tempo.
- Plugins no ecossistema OpenAI (https://developers.openai.com/plugins/build/plugins) empacotam skills e, opcionalmente, apps e servidor MCP. O `plugin.json` na raiz do repositório segue esse formato: as skills de `skills/` são descobertas sem campo extra. A instalação por marketplace exige um `marketplace.json` que este repositório ainda não traz.
- No Codex, o caminho mais simples é `node fabrica.mjs skills --codex` (liga as skills em `~/.agents/skills`; reinicie o Codex) e o `AGENTS.md` da raiz. Fontes: https://learn.chatgpt.com/docs/build-skills e https://learn.chatgpt.com/docs/agent-configuration/agents-md
- Claude.ai: `node scripts/skill_zip.mjs` gera `dist/skills-zip/<skill>.zip`; em Customize > Skills, envie o zip e ative (https://support.claude.com/en/articles/12512198-how-to-create-custom-skills).
