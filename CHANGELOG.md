# Changelog

Todas as mudanças relevantes deste projeto ficam registradas aqui.

O formato segue o [Keep a Changelog](https://keepachangelog.com/pt-BR/1.1.0/), e o projeto adota o [versionamento semântico](https://semver.org/lang/pt-BR/).

## [5.0.0] — 2026-12-07

### Adicionado

- **Nome e marca Adwright** ("a fábrica de criativos com IA"): logo, ícone, banner, paleta e fontes em `assets/brand/`, guia em `docs/brand.md`. O comando de terminal continua `node fabrica.mjs`.
- **Skill `comecar`** para leigos: inventário em linguagem simples (o que você quer, o que já tem, contas e integrações, máquina e orçamento), detecção de ambiente, chaves e conectores, proposta de caminho grátis ou pago. Total de 13 skills; a de entrada passa a se chamar `adwright` e chama a `comecar` primeiro.
- **7 comandos de barra** em `commands/` (`/adwright:comecar`, `anuncio`, `igual`, `lote`, `voz`, `revisar`, `entregar`) e **5 subagentes** em `agents/` (construtor-de-filme, construtor-de-variacao, critico-imagem, critico-som, diretor-de-voz).
- **`efeitos_sob_a_voz`** no núcleo (`scripts/efeitos_sob_a_voz.py` e opção do `fabrica.mjs`): efeitos abaixados sob a voz.
- **OpenAI Codex**: `node fabrica.mjs skills --codex`, `AGENTS.md` e `plugin.json` na raiz.
- **ChatGPT**: GPT personalizado em `gpt/` (instruções, conversation starters e `gpt/scripts/gpt_pacote.mjs`, que gera os arquivos de conhecimento).
- **Claude.ai**: `node scripts/skill_zip.mjs` gera um zip por skill.
- **`short-description`** no frontmatter de todas as skills, para a lista de skills das plataformas.

### Alterado

- Plugin e marketplace do Claude Code em 5.0.0, com o nome `adwright`; repositório renomeado para `adwright`.
- README em inglês e em português refeitos: instalação por plataforma, conversa de exemplo, comandos, subagentes e as 13 skills.

## [4.0.0] — 2026-12-05

### Adicionado

- **Biblioteca de 12 skills por frente** em `skills/`: fabrica (roteador), roteiro-e-copy, engenharia-reversa, voz-dirigida, edicao, motion-2d, 3d-fotorrealista, som, critica-e-qualidade, variacoes-em-lote, identidade-visual e entrega. Cada uma com `SKILL.md`, `references/` e `evals/evals.json`.
- **Plugin e marketplace do Claude Code** em `.claude-plugin/` (`plugin.json` e `marketplace.json`).
- **Validador** `scripts/validar_skills.mjs` (`npm run validar`): frontmatter, links, caminhos `${CLAUDE_PLUGIN_ROOT}`, evals e versão do plugin; PASSA ou FALHA por skill.
- **CI** em `.github/workflows/ci.yml`: sintaxe, validador e testes rápidos, sem Chromium, GPU nem chave de API.

### Alterado

- `node fabrica.mjs skills` liga todas as skills da Fábrica (link simbólico; cópia no Windows), mantendo as de terceiros e as opções `--listar`, `--so` e `--forcar`.
- O manual passa a ter só as regras globais; o detalhe de cada etapa mora na skill correspondente.
- README em inglês e em português.

## [3.0.0] — 2026-12-04

### Adicionado

- **Engenharia reversa de anúncios** (capítulo 15, `scripts/engenharia_reversa.py`): desmonta o vídeo de referência em números (cortes, ritmo, folha de quadros) para virar molde, cenas e um clone fiel na estrutura, com texto próprio.
- **Conferência de cópia** (`scripts/conferir_copia.py`): acusa trechos de roteiro iguais ao da referência, antes de gerar a voz.
- **Entonação medida** (capítulo 17): régua de ritmo, pitch, finais e pausas (`voz_regua.py`), nota de 0 a 100 por tomada (`voz_nota.py`), conferência acústica de pronúncia (`voz_pronuncia.py`), texto dirigido automático (`voz_dirigir.py`) e lote com escolha da melhor tomada (`voz_lote.py`); `voz_avaliar.py` e `voz_dirigida.py` passam a usar a régua.
- **Stack ampliada** (capítulo 16): ferramentas e skills novas por etapa e a escolha do motor principal.
- **Pacote de skills**: a pasta `skills/` traz a skill `fabrica` e `skills/terceiros.json`, com a fonte, a licença e o tamanho das skills de terceiros (GSAP, three.js, HyperFrames, Hallmark, Reanimate e outras). O novo `node fabrica.mjs skills` (`--listar`, `--so`, `--forcar`) liga a fabrica ao Claude Code e baixa as demais direto da fonte, sem redistribuí-las.
- **`scripts/inicios.py`**: início audível de cada palavra, onde o impacto deve cair.
- **`scripts/deesser.py`**: de-esser de fase zero para os /s da voz.

### Corrigido

- **Mixagem**: os valores do capítulo 13 (música e sidechain) valem também nos filmes 2D.
- **Limitador**: `vo_montar.py` ganha um limitador em −1 dBFS, que segura os estouros de plosiva.
- `.gitignore` passa a incluir `criativos/`, para o trabalho de cliente nunca entrar num clone.

## [2.2.0] — 2026-11-26

### Adicionado

- Narração no tempo (capítulo 1): a imagem não muda no meio da frase, e os tempos saem das palavras medidas no `vo.wav` final.
- Crítica (capítulos 1 e 8): julgar no movimento, com folha a 4 quadros por segundo e render rápido em movimento, além da folha de contato; achados "filme que só funciona parado" e "começo arrastado".
- Render e entrega (capítulos 1 e 8): mandar a prévia antes do final, um render pesado por vez, conferir a data do arquivo de saída, e a especificação de filme para apresentação (16:9, cópia para celular, PDF e PPTX com o vídeo embutido, PDF montado das imagens dos slides).
- Técnicas de motion (capítulo 6): abertura de marca montada no tempo da música e saída por mergulho de claro para claro.
- 3D (capítulo 11): logo a partir do SVG da marca, furos pela regra par-ou-ímpar, coordenadas absolutas e limpeza do contorno antes do chanfro.
- Voz (capítulos 8 e 12): o `eleven_v3` engole a última letra de uma sigla no fim da frase, e como contornar.
- Solução de problemas (capítulo 8): tabela de After Effects por script (3D Clássico com desfoque de movimento, `setParentWithJump`, diálogos, tempo limite do `osascript`, PNG em 8 bits) e a armadilha do zsh com opções do `ffmpeg` numa variável.
- Guia em PDF atualizado com as mesmas lições.

## [2.1.1] — 2026-11-17

### Adicionado

- Guia "Contas gratuitas, passo a passo" (README, capítulo 3 e guia em PDF): Fish Audio, ElevenLabs, Ollama, OpenRouter, GitHub e bancos de fontes e texturas, com onde clicar, onde pegar a chave e onde colar.
- Dicas para render mais com as cotas gratuitas.

### Alterado

- O caminho gratuito ganhou mais destaque no README, no manual e no guia em PDF, com as três vozes gratuitas (Kokoro, Fish Audio e ElevenLabs).
- Preço de referência do plano Starter da ElevenLabs atualizado para a partir de US$ 6 por mês.

## [2.1.0] — 2026-11-16

### Adicionado

- Instalação em um comando para Windows (`instalar/windows.ps1`, via winget), macOS (`instalar/macos.sh`, via Homebrew) e Linux (`instalar/linux.sh`, via apt).
- Comandos `npm run` iguais nos três sistemas: `verificar`, `demo`, `novo`, `contato`, `previa`, `final`, `audio` e `checar`.
- Documentação: o caminho gratuito (capítulo 3) passa a ser o passo a passo principal, com instalação por sistema e o agente com Ollama no PowerShell; tabela de versões de referência no capítulo 2; solução de problemas de instalação no Windows no capítulo 8; capítulo de instalação no guia em PDF.

### Alterado

- Documentação e guia em PDF reescritos em tom de manual; o capítulo 14 é o making-of de A bancada.
- O capítulo 4 passa a apresentar os serviços pagos como opcionais, para ir além numa etapa específica.

## [2.0.1] — 2026-11-16

### Adicionado

- `scripts/trilha_eleven.py`: trilha gerada na ElevenLabs Music a partir de um plano de seções (`musica.json`) e alinhada à fala, medindo no áudio a virada e o impacto final.
- `exemplos/bancada/musica.json`: o plano de composição da trilha do anúncio.

### Alterado

- O exemplo A bancada usa trilha gerada por IA (estilo trailer).
- Capítulo 13 da documentação: seção sobre a música produzida como opção paga.

## [2.0.0] — 2026-11-16

Motor 3D fotorrealista, pesquisa de referências, look-dev, voz dirigida e crítica independente, todos com medição.

### Adicionado

- **Motor 3D fotorrealista** em `lib/3d/` (three.js, WebGL): profundidade de campo de lente fina, desfoque de movimento e sombra de luz de área por acumulação de 192 a 768 amostras por quadro; estúdio com HDRI e softboxes posicionados por cálculo; chão com reflexo renderizado; materiais físicos; bloom só de emissivos; aparelhos genéricos modelados em código.
- **Renderizador 3D** `lib/3d/render.mjs`: metadados de tempo e som (`--meta`), folha de contato (`--contact`), contraste medido das legendas (`--contrast`), quadros avulsos (`--at`), trecho em MP4 (`--range`) e master sem acabamento (`--limpo`).
- **Filme novo** `exemplos/bancada/` ("A bancada"): 16 planos em 35 s, cortes secos, três mundos de luz, cada corte e cada evento presos à palavra falada.
- **Voz dirigida** `scripts/voz_dirigida.py` (ElevenLabs): amostras de tom, bloco com marcações de direção e sementes, modo diálogo e junção de vozes. Campos `falas_dirigidas` e `vozes` no roteiro.
- **`scripts/finalizar3d.sh`** e os atalhos `make contato3d`, `contraste3d`, `audio3d`, `previa3d`, `final3d`, `voz-amostras` e `voz-dirigida`.
- **Duas etapas novas no método**: pesquisa de referências (etapa 2) e look-dev (etapa 6). O método passa de 8 para 10 etapas.
- **Crítica independente**: dois críticos que não construíram o filme, um de imagem e um de montagem e som, com medições objetivas e correções numéricas. Rubrica ampliada.
- **Documentação**: manual renumerado de 0 a 14, com capítulos novos sobre pesquisa de referências, look-dev, 3D fotorrealista, voz dirigida, som e o estudo de caso; índice com caminhos de leitura; relatório técnico; bibliografia ampliada.
- **Modelos novos** em `templates/`: quadro de referências e quadros de estilo.
- **Padrão de repositório**: código de conduta, política de segurança, formulários de issue e modelo de pull request.

### Alterado

- **A crítica do construtor deixa de ser aprovação.** O critério de saída passa a ser "todos os critérios ≥ 8 pela crítica independente, ou exceção registrada por escrito".
- **A etapa de voz muda de ordem**: o tom é aprovado em amostras curtas antes de gerar o roteiro inteiro. A conferência automática passa a ser descrita como filtro, e a aprovação é de ouvido.
- **Mixagem**: o sidechain da música passa a ser configurável (`--duck-threshold`, `--duck-ratio`, `--duck-attack`, `--duck-release`, `--music-db`), por uma alteração local de uma linha em `vendor/motion-reel` (documentada em `vendor/README.md`).
- `scripts/voz_por_frase.py` aceita o motor ElevenLabs além da Fish Audio.
- `scripts/voz_avaliar.py` termina lembrando que a aprovação final da voz é de ouvido.
- README, guia em PDF e `CITATION.cff` atualizados.
- O campo `falas_v3` do roteiro dá lugar a `falas_dirigidas` (o antigo continua aceito).

### Regras medidas

- Rubrica com medição: ocupação do quadro, preto profundo (percentil 5 ≤ 8/255) e cortes secos.
- Som: música cerca de 9 LU abaixo da voz nos intervalos; nenhum efeito mais de 15 dB abaixo da voz.
- Impacto no início audível da palavra (o `t0` do Whisper adianta de 50 a 235 ms).
- Contraste de legenda medido no quadro renderizado, meta 4,5:1.

### Escopo

- O motor 3D usa a GPU por WebGL 2; os tempos de referência são de um notebook com Apple M1 Pro.
- Os scripts de logo em `ae/logo3d/` são um ponto de partida opcional.
- O manual mede o arquivo entregue e o processo; desempenho de veiculação fica fora do escopo.

## [1.1.0] — 2026-11-16

### Adicionado

- Criativo de divulgação do próprio projeto (`exemplos/divulgacao`), feito com o kit: narração em diálogo, 60 fps, −14 LUFS.
- Voz: `voz_fish.mjs` (Fish Audio, modelo gratuito), `voz_por_frase.py` (entonação controlada frase a frase) e `voz_dialogo.py` (diálogo entre vozes).
- `lib/cena.js`: `vidro()` com desfoque real do fundo, fundo com campos de luz (`bgCampos`), `wt` com grafias alternativas, contraste automático do texto no tema escuro.

### Alterado

- `voz_avaliar.py`: "60" e "sessenta" contam como a mesma palavra.

## [1.0.0] — 2026-11-16

### Adicionado

- Método em 8 etapas documentado (`docs/`), com relatório técnico e referências em ABNT.
- Duas trilhas: gratuita (Ollama com modelos abertos, Kokoro, three.js ou Blender) e paga (Claude, ElevenLabs, After Effects).
- Biblioteca `lib/cena.js` de primitivas de motion design e harness `lib/motion.js`.
- Scripts de voz, avaliação às cegas, montagem da narração, trilha, variações, finalização e conferência de entrega.
- Automação do logo 3D no After Effects (`ae/logo3d/`).
- Exemplo completo (`exemplos/demo/`) e guia em PDF (`dist/`).
- Motor `motion-reel` 1.3.0 incluído em `vendor/` (MIT).

[2.0.0]: https://github.com/FilipeMolinariMoura/fabrica-de-criativos/releases/tag/v2.0.0
[1.1.0]: https://github.com/FilipeMolinariMoura/fabrica-de-criativos/releases/tag/v1.1.0
[1.0.0]: https://github.com/FilipeMolinariMoura/fabrica-de-criativos/releases/tag/v1.0.0
