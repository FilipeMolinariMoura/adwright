# Changelog

Todas as mudanças relevantes deste projeto ficam registradas aqui.

O formato segue o [Keep a Changelog](https://keepachangelog.com/pt-BR/1.1.0/), e o projeto adota o [versionamento semântico](https://semver.org/lang/pt-BR/).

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

- **Mixagem**: os valores do capítulo 13 (música e sidechain) passam a valer também nos filmes 2D; antes só o 3D os recebia e a cama do 2D ficava cerca de 30 LU abaixo da voz.
- **Limitador**: `vo_montar.py` ganha um limitador em −1 dBFS, que segura os estouros de plosiva que a compressão levava a 0 dBFS.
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

- Documentação e guia em PDF reescritos em tom de manual: cada lição virou recomendação de boa prática, e o capítulo 14 virou o making-of de A bancada.
- O capítulo 4 passa a apresentar os serviços pagos como opcionais, para ir além numa etapa específica.

## [2.0.1] — 2026-11-16

### Adicionado

- `scripts/trilha_eleven.py`: trilha gerada na ElevenLabs Music a partir de um plano de seções (`musica.json`) e alinhada à fala, medindo no áudio a virada e o impacto final.
- `exemplos/bancada/musica.json`: o plano de composição da trilha do anúncio.

### Alterado

- O vídeo de A bancada passa a usar a trilha gerada por IA (estilo trailer), escolhida de ouvido entre três opções. A imagem é a mesma: só o áudio foi refeito.
- Capítulo 13 da documentação: seção sobre a música produzida como opção paga.

## [2.0.0] — 2026-11-16

A versão 2 leva o método do vídeo correto ao vídeo com cara de filme de produto: motor 3D fotorrealista, pesquisa de referências, look-dev, voz dirigida e crítica independente, todos com medição.

### Adicionado

- **Motor 3D fotorrealista** em `lib/3d/` (three.js, WebGL): profundidade de campo de lente fina, desfoque de movimento e sombra de luz de área por acumulação de 192 a 768 amostras por quadro; estúdio com HDRI e softboxes posicionados por cálculo; chão com reflexo renderizado; materiais físicos; bloom só de emissivos; aparelhos genéricos modelados em código.
- **Renderizador 3D** `lib/3d/render.mjs`: metadados de tempo e som (`--meta`), folha de contato (`--contact`), contraste medido das legendas (`--contrast`), quadros avulsos (`--at`), trecho em MP4 (`--range`) e master sem acabamento (`--limpo`).
- **Filme novo** `exemplos/bancada/` ("A bancada"): 16 planos em 35 s, cortes secos, três mundos de luz, cada corte e cada evento presos à palavra falada.
- **Voz dirigida** `scripts/voz_dirigida.py` (ElevenLabs): amostras de tom, bloco com marcações de direção e sementes, modo diálogo e junção de vozes. Campos `falas_dirigidas` e `vozes` no roteiro.
- **`scripts/finalizar3d.sh`** e os atalhos `make contato3d`, `contraste3d`, `audio3d`, `previa3d`, `final3d`, `voz-amostras` e `voz-dirigida`.
- **Duas etapas novas no método**: pesquisa de referências (etapa 2) e look-dev (etapa 6). O método passa de 8 para 10 etapas.
- **Crítica independente**: dois críticos que não construíram o filme, um de imagem e um de montagem e som, com medições objetivas e correções numéricas. Rubrica ampliada.
- **Documentação**: manual renumerado de 0 a 14, com capítulos novos sobre pesquisa de referências, look-dev, 3D fotorrealista, voz dirigida, som e o estudo de caso; índice com caminhos de leitura; relatório técnico na versão 2; bibliografia ampliada.
- **Modelos novos** em `templates/`: quadro de referências e quadros de estilo.
- **Padrão de repositório**: código de conduta, política de segurança, formulários de issue e modelo de pull request.

### Alterado

- **A crítica do construtor deixa de ser aprovação.** O critério de saída passa a ser "todos os critérios ≥ 8 pela crítica independente, ou exceção registrada por escrito".
- **A etapa de voz muda de ordem**: o tom é aprovado em amostras curtas antes de gerar o roteiro inteiro. A conferência automática passa a ser descrita como filtro, e a aprovação é de ouvido.
- **Roteiro do anúncio do projeto** reescrito no meio (de 84 para 78 palavras); o gancho ficou.
- **Mixagem**: o sidechain da música passa a ser configurável (`--duck-threshold`, `--duck-ratio`, `--duck-attack`, `--duck-release`, `--music-db`), por uma alteração local de uma linha em `vendor/motion-reel` (documentada em `vendor/README.md`).
- `scripts/voz_por_frase.py` aceita o motor ElevenLabs além da Fish Audio.
- `scripts/voz_avaliar.py` termina lembrando que a aprovação final da voz é de ouvido.
- README, guia em PDF e `CITATION.cff` reescritos para a versão 2.
- O campo `falas_v3` do roteiro dá lugar a `falas_dirigidas` (o antigo continua aceito).

### Destaques técnicos

- **Rubrica com medição.** Ocupação do quadro, preto profundo (percentil 5 ≤ 8/255) e cortes secos passam a ser medidos contra as referências.
- **Crítica independente.** Dois críticos que não construíram o filme, um de imagem e um de montagem e som, devolvem ajustes em números.
- **Voz aprovada em amostras de tom.** O filtro automático confere palavras e entonação; a emoção é aprovada de ouvido, antes de gerar o roteiro inteiro.
- **Som medido além do loudness.** Música cerca de 9 LU abaixo da voz nos intervalos e nenhum efeito mais de 15 dB abaixo da voz.
- **Impacto no início audível da palavra.** O `t0` do Whisper fica de 50 a 235 ms adiantado; impactos usam o início medido no áudio.
- **Contraste de legenda medido** no quadro renderizado, com meta de 4,5:1.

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
