# 16. Stack ampliada: ferramentas e skills novas

[← 15. Engenharia reversa](15-engenharia-reversa.md) · [Índice](README.md) · Próximo: [17. Entonação →](17-entonacao.md)

> Levantamento feito em 3 de dezembro de 2026, com instalação e teste num Mac Apple Silicon (M1 Pro, 16 GB, macOS sem Homebrew, Node 22.23, uv 0.13). Versões, licenças e preços mudam: confira de novo antes de publicar.

Este capítulo avalia quinze ferramentas e skills de agente candidatas a entrar no método. Para cada uma: o que é, a licença, em que etapa ela entra, como instalar, como usar e, tão importante quanto, quando **não** usar. No fim está a recomendação de arquitetura: qual motor de render fica como principal.

A regra que guiou a escolha é a mesma do resto do manual: nada entra no método se quebrar a função pura do tempo (o filme como função de `t`), a narração como fonte dos tempos (`vo.json`) ou a entrega medida (60 fps, −14 LUFS).

## 16.1 Mapa: o que entra em qual etapa

| Ferramenta | Tipo | Licença | Etapa principal | Situação nesta máquina |
|---|---|---|---|---|
| reanimate | Skill de agente | MIT | 2. Referências e engenharia reversa; 9. Crítica | Skill instalada; scripts pedem Bun (não instalado) |
| whisper.cpp | CLI em C/C++ | MIT | 5. Narração no tempo; 2. Referências | Compilado e testado |
| Remotion | Biblioteca e CLI (React) | Própria: grátis até 3 pessoas | 7. Filme (motor alternativo) | Render de 2 s testado; skills só no nível de projeto |
| MediaPipe | Biblioteca Python | Apache-2.0 | 2. Referências; 7. Filme | Testado num ambiente uv temporário |
| rembg | CLI e biblioteca Python | MIT | 6. Look-dev; 7. Filme | Instalado e testado |
| Demucs | CLI e biblioteca Python | MIT | 2. Referências; 8. Som | Instalado e testado |
| auto-editor | CLI | Unlicense (domínio público) | 4. Voz (tomadas brutas); 2. Referências | Já instalado; testado |
| OpenMontage | Sistema de agente completo | AGPL-3.0 | Referência de orquestração | Não instalado (licença e peso) |
| HyperFrames | Biblioteca, CLI e skills | Apache-2.0 | 7. Filme (motor alternativo) | Render de 2 s testado (GSAP e three.js); skills instaladas |
| ElevenLabs (skills) | Skills de agente | MIT | 4. Voz; 8. Som | Não instaladas (pedem login e chave) |
| canvas-design | Skill de agente | Apache-2.0 | 6. Look-dev | Instalada |
| threejs-skills | Coleção de skills | MIT | 7. Filme (3D) | Instaladas (11 de 13) |
| emil-design-eng | Skill de agente | MIT | 6. Look-dev; 7. Filme; 9. Crítica | Instalada, com `choreograph` e `animation-vocabulary` |
| gsap-skills | Coleção de skills | MIT | 7. Filme | Instaladas (5 de 8) |
| Hallmark | Skill de agente | MIT | Páginas de apoio (aprovação, landing) | Instalada, sem o gancho de edição |

As skills ficam em `~/.claude/skills` (nível de usuário), instaladas pelo instalador oficial `npx skills add`, que registra a origem para `npx skills update`. Os CLIs Python ficam em `~/.local/bin` pelo `uv tool install`.

## 16.2 Referências e engenharia reversa

### reanimate

**O que é.** Skill de agente de Niaz Morshed ([NiazMorshed2007/reanimate](https://github.com/NiazMorshed2007/reanimate), cerca de 3,1 mil estrelas, último commit em 31/10/2026). Ela clona uma animação a partir de um site, uma gravação de tela, um MP4, um GIF ou um Lottie: captura a referência quadro a quadro, escreve uma especificação de movimento (gatilho, ordem, atraso, duração, curva), reconstrói em código e grava o clone para comparar com a referência até os números baterem (±80 ms por passo, ou ≤ 2 % de diferença média de pixel no modo exato). Cobre CSS, WAAPI, canvas, WebGL e three.js, com relógio virtual para captura determinística.

**Nome ambíguo.** Existe também o *reanimate* em Haskell (biblioteca de animação vetorial em SVG, de David Himmelstrup). Ele não tem relação com anúncio nem com agente e ficou fora. A escolha aqui é a skill, porque ela resolve exatamente a etapa de engenharia reversa do método.

**Licença.** MIT. Fontes, imagens e código copiados de terceiros continuam sendo deles: a skill copia o **movimento**, a marca e o texto são os nossos.

**Etapa.** 2. Referências e engenharia reversa: tirar de um anúncio de referência o tempo e a curva exatos de uma entrada, de um letreiro cinético ou de uma transição. 9. Crítica: a comparação lado a lado com números serve de prova de que o nosso filme tem o ritmo pedido.

**Instalação.**

```bash
npx skills add NiazMorshed2007/reanimate -g -a claude-code -y
# pré-requisito dos scripts: Bun 1.1 ou mais novo
# o primeiro uso roda setup.sh, que baixa o Chromium do Playwright e um ffmpeg estático (cerca de 250 MB)
```

**Uso típico.**

```text
/reanimate a entrada do título de 0:03 a 0:05 de refs/ref02.mp4, em exemplos/<filme>/film.js, fiel ao movimento
```

**Quando não usar.** Referência longa (ela foi feita para trechos de segundos, não para um filme de 30 s); página com login, YouTube ou Loom (grave a tela antes); quando o objetivo é copiar o visual de uma marca alheia. A pasta `.reanimate/` com as evidências vai para o `.gitignore`.

### Demucs

**O que é.** Separador de fontes musicais da Meta, hoje mantido por Alexandre Défossez em [adefossez/demucs](https://github.com/adefossez/demucs) (o repositório original da Meta foi arquivado). A versão 4.1.0 no PyPI troca o torchaudio por `sphn` e baixa os pesos pelo Hugging Face.

**Licença.** MIT.

**Etapa.** 2. Referências: separar a voz da trilha de um anúncio de referência para medir cada uma (ritmo da fala, BPM e virada da música, nível dos efeitos). 8. Som: isolar a voz de uma gravação com ruído de fundo antes do `vo_montar.py`.

**Instalação.**

```bash
uv tool install --python 3.12 demucs --with numpy
```

O `--with numpy` é necessário: a 4.1.0 importa NumPy sem declarar a dependência e quebra na primeira execução.

**Uso típico.**

```bash
demucs --two-stems=vocals -d mps -o sep refs/ref.wav     # voz e "todo o resto"
demucs -n htdemucs_ft -d mps -o sep refs/ref.wav          # 4 trilhas, mais lento e mais limpo
```

Teste: 10 s de uma referência separados em voz e acompanhamento em 30 s, incluindo o download do modelo `htdemucs` e o carregamento na GPU (`mps`). Saída em 44,1 kHz estéreo.

**Quando não usar.** Na nossa própria trilha (ela já sai separada, por construção). Para publicar música de terceiros separada: separar não muda o direito autoral. Para limpar a narração do ElevenLabs ou do Kokoro: ela já vem limpa, e a separação só adiciona artefatos.

### MediaPipe

**O que é.** Biblioteca do Google para visão em tempo real ([google-ai-edge/mediapipe](https://github.com/google-ai-edge/mediapipe)): segmentação de pessoa, 478 pontos do rosto, pose, mãos, detecção de objetos. Roda na CPU, com modelos `.tflite` de poucos MB.

**Licença.** Apache-2.0 (código e modelos oficiais).

**Etapa.** 2. Referências: medir onde está o rosto em cada quadro de uma referência (enquadramento, regra do terço, quanto do quadro a pessoa ocupa). 7. Filme: máscara de pessoa para colocar o título **atrás** de quem fala, reenquadrar 16:9 em 9:16 seguindo o rosto, e manter a legenda longe da boca.

**Instalação.** Não precisa ficar global. Um script com dependências no cabeçalho, rodado pelo uv:

```python
# /// script
# requires-python = ">=3.11,<3.13"
# dependencies = ["mediapipe", "numpy", "pillow"]
# ///
```

Os modelos vêm do repositório oficial:

```bash
curl -LO https://storage.googleapis.com/mediapipe-models/image_segmenter/selfie_segmenter/float16/latest/selfie_segmenter.tflite
curl -LO https://storage.googleapis.com/mediapipe-models/face_landmarker/face_landmarker/float16/latest/face_landmarker.task
```

**Uso típico.** `uv run --python 3.12 scripts/mediapipe_quadro.py quadro.png modelos/ saida/`, usando a API de tarefas (`vision.ImageSegmenter`, `vision.FaceLandmarker`). Teste: um quadro 9:16 com duas pessoas deu a máscara de pessoa e 2 rostos com 478 pontos cada, em 17 s contando a instalação do ambiente (mediapipe 1.2.3, Python 3.12).

**Quando não usar.** Como recorte final de alta qualidade: o modelo de selfie trabalha em baixa resolução e a borda fica mole. Para isso, rembg com BiRefNet ou rotoscopia. Em Python 3.13 ou mais novo, ainda sem pacote. Nunca a API antiga `mp.solutions`: use a de tarefas.

### whisper.cpp

**O que é.** O Whisper reescrito em C/C++ sobre a ggml, por Georgi Gerganov ([ggml-org/whisper.cpp](https://github.com/ggml-org/whisper.cpp), versão 1.9.6 de 23/11/2026). Um binário de 9 MB, sem Python e sem PyTorch, com Metal no Apple Silicon e CUDA, Vulkan ou CPU nos outros sistemas.

**Licença.** MIT. Os pesos do Whisper são MIT (OpenAI).

**Etapa.** 5. Narração no tempo (alternativa ao mlx-whisper) e 2. Referências (transcrever a fala de uma referência).

**Instalação sem Homebrew.** O Xcode Command Line Tools já basta; o CMake vem do PyPI pelo uv. A compilação leva cerca de 30 s com 4 núcleos.

```bash
uv tool install cmake
git clone --depth 1 https://github.com/ggml-org/whisper.cpp ~/.local/src/whisper.cpp
cd ~/.local/src/whisper.cpp
cmake -B build -DCMAKE_BUILD_TYPE=Release -DBUILD_SHARED_LIBS=OFF -DWHISPER_BUILD_TESTS=OFF
cmake --build build -j 4 --config Release --target whisper-cli
cp build/bin/whisper-cli ~/.local/bin/
mkdir -p ~/.local/share/whisper.cpp/models
curl -L -o ~/.local/share/whisper.cpp/models/ggml-large-v3-turbo-q5_0.bin \
  https://huggingface.co/ggerganov/whisper.cpp/resolve/main/ggml-large-v3-turbo-q5_0.bin   # 574 MB
```

**Uso típico.** Áudio em WAV 16 kHz mono; tempo por palavra com `-ml 1`, ou tempo por token alinhado por DTW (mais preciso) com `-dtw`, que exige desligar a atenção rápida (`-nfa`):

```bash
ffmpeg -i vo.wav -ar 16000 -ac 1 vo16.wav
whisper-cli -m ~/.local/share/whisper.cpp/models/ggml-large-v3-turbo-q5_0.bin \
  -l pt -nfa -dtw large.v3.turbo -ojf -of vo_tempos -f vo16.wav
```

O JSON completo (`-ojf`) traz `t_dtw` de cada token em centésimos de segundo.

**Comparação com o mlx-whisper (mesmos 10 s, modelo large-v3-turbo, a frio).** whisper.cpp: 2,5 s com DTW. mlx-whisper: 6,6 s. A transcrição foi a mesma; o início das palavras difere em até 0,2 s entre os dois. Isso confirma a regra do capítulo 1: o impacto vai no início **audível** medido, nunca no número cru do reconhecedor.

**Quando não usar.** Não troque o `vo_montar.py` agora: ele já usa o mlx-whisper, já tem os tempos de palavra testados nos filmes do manual e o ganho de velocidade não muda o tempo de produção. O whisper.cpp vale para Windows e Linux sem placa NVIDIA (dispensa o PyTorch de 1 GB), para transcrever lotes de referências e quando o Python não estiver disponível.

### auto-editor

**O que é.** Editor automático de linha de comando de WyattBlue ([WyattBlue/auto-editor](https://github.com/WyattBlue/auto-editor)): corta silêncio e trechos parados de áudio e vídeo, e exporta a linha do tempo para Premiere, DaVinci Resolve, Final Cut e Shotcut.

**Licença.** Unlicense (domínio público) para o código; os recursos visuais próprios do projeto têm licença separada.

**Etapa.** 4. Voz, só para gravação **humana** bruta: tirar respiros longos e silêncios antes de montar. 2. Referências: encurtar uma gravação de tela de produto antes de capturar as telas.

**Instalação.** Já está em `~/.local/bin` pela uv (versão 29.3.1). A mais nova no GitHub é a 31.11.0 (28/11/2026): `uv tool upgrade auto-editor` atualiza se o PyPI já tiver a versão; senão, use o binário da página de versões.

**Uso típico.**

```bash
auto-editor gravacao.wav --edit audio:threshold=0.04 --margin 0.1s -o gravacao_limpa.wav --no-open
auto-editor tela.mp4 --edit motion:threshold=0.02 --export resolve -o tela.xml
```

Teste: 10 s de fala viraram 9,67 s em 0,1 s de processamento.

**Quando não usar.** Na narração sintetizada e dirigida: as pausas são parte da interpretação, e cortar depois muda o `vo.json` e o ritmo aprovado de ouvido. No áudio final mixado.

## 16.3 Voz

### ElevenLabs: as skills oficiais

**O que é.** A ElevenLabs publica [elevenlabs/skills](https://github.com/elevenlabs/skills), com skills para texto em fala, fala em texto (Scribe), efeitos sonoros, música, isolador de voz, troca de voz e dublagem. A API em si já está no método (`scripts/voz_dirigida.py`, `scripts/trilha_eleven.py`, capítulos 4 e 12).

**Licença.** Skills em MIT; a API é paga, com uso comercial a partir do plano Starter.

**Etapa.** 4. Voz e 8. Som.

**Por que não foram instaladas.** Cada SKILL.md manda o agente rodar `npx -y @elevenlabs/cli@latest onboard init` quando `ELEVENLABS_API_KEY` não está no ambiente: o comando faz login e grava uma chave no projeto. No método a chave mora no `.env` e não é exportada no shell, então o agente cairia nesse fluxo. Os nossos scripts também já guardam as lições que custaram caro (modelo `eleven_v3`, `language_code: "pt"`, sementes, palavra extra no fim da sigla), e as skills não sabem delas.

**Se quiser instalar mesmo assim.** Só as que acrescentam algo, e com a chave já exportada na sessão:

```bash
npx skills add elevenlabs/skills -g -a claude-code -y --skill sound-effects voice-isolator
```

**Uso típico.** `sound-effects` para um efeito que a síntese em código não alcança (texturas, foley); `voice-isolator` como alternativa paga ao Demucs para limpar a voz de uma referência.

**Quando não usar.** Para a narração do filme: o caminho continua sendo `voz_dirigida.py`, com amostras de tom e aprovação de ouvido (capítulo 12). Nunca deixe uma skill gravar ou trocar a chave.

## 16.4 Look-dev e design

### canvas-design

**O que é.** Skill da Anthropic ([anthropics/skills](https://github.com/anthropics/skills/tree/main/skills/canvas-design)) que escreve primeiro uma "filosofia de design" em Markdown e depois a expressa numa peça estática em PNG ou PDF, com fontes livres incluídas.

**Licença.** Apache-2.0 (arquivo `LICENSE.txt` da skill).

**Etapa.** 6. Look-dev: pranchas de clima e variações de direção de arte antes do quadro de estilo de verdade; também capa de PDF de aprovação e miniatura.

**Instalação.** `npx skills add https://github.com/anthropics/skills -g -a claude-code -y --skill canvas-design`

**Uso típico.** "Use canvas-design para três pranchas de clima 1080×1920 para o filme X, a partir de `briefing.md` e da paleta da marca."

**Quando não usar.** Para o quadro de estilo final: ele sai do motor do filme (capítulo 10), senão aprova-se uma imagem que o motor não reproduz. Para tela de produto ou logo: só a interface e o vetor reais.

### emil-design-eng (e duas irmãs)

**O que é.** A skill de design engineering de Emil Kowalski ([emilkowalski/skills](https://github.com/emilkowalski/skills), 21 skills). Ela obriga o agente a justificar cada movimento: se deve animar, qual propriedade, qual curva, quanto tempo, como interrompe. Junto foram instaladas `choreograph` (ordem, sobreposição e o que fica parado quando vários elementos se movem) e `animation-vocabulary` (o nome exato de um efeito descrito de forma vaga).

**Licença.** MIT.

**Etapa.** 6. Look-dev e 7. Filme (decisões de curva e coreografia); 9. Crítica (`review-animations`, se instalada, revisa o código de movimento com régua alta).

**Instalação.**

```bash
npx skills add emilkowalski/skills -g -a claude-code -y --skill emil-design-eng choreograph animation-vocabulary
```

**Uso típico.** "Com choreograph, defina a ordem e a sobreposição da entrada dos quatro cartões na frase 3 do `vo.json`."

**Quando não usar.** As regras foram escritas para interface (hover, toque, popover, 150 a 300 ms). Num anúncio, o tempo de cada movimento vem da frase e da palavra, e um gesto de câmera pode durar segundos. Use o raciocínio, não os números de interface.

### Hallmark

**O que é.** Skill de design "anti-cara-de-IA" de Hassan El Mghari ([nutlope/hallmark](https://github.com/nutlope/hallmark), versão 2.0.0, apoiada pela Together AI) para páginas web: um piso de regras que não se negociam (nada de degradê roxo-azul, nada de métrica ou depoimento inventado, um tema por vez, rótulos sem caixa-alta espaçada), um linter (`sloplint.mjs`) e os modos `audit` e `redesign`.

**Licença.** MIT.

**Etapa.** Fora do filme: páginas de aprovação, a página do repositório, a landing de um produto quando ela também for material do anúncio. Várias regras batem com as nossas (só interface real, nada de número sem fonte, nada de título centralizado sobre degradê).

**Instalação.** `npx skills add nutlope/hallmark -g -a claude-code -y`. O script `install-hook.mjs` (gancho que roda o linter a cada edição) é opcional e **não** foi instalado.

**Uso típico.** `/hallmark audit pagina/index.html` para uma lista ordenada de correções sem editar.

**Quando não usar.** No código do filme. Com `TOGETHER_API_KEY` definida, ela gera imagens pela Together AI (FLUX): não defina. O modo `study` lê URLs arbitrárias, o que abre espaço para injeção de instruções: só em páginas confiáveis.

## 16.5 Filme

### gsap-skills

**O que é.** As skills oficiais da GreenSock ([greensock/gsap-skills](https://github.com/greensock/gsap-skills)): API básica, linhas do tempo, plugins, utilitários, desempenho, ScrollTrigger e frameworks.

**Licença.** Skills em MIT. O GSAP, incluindo SplitText e MorphSVG, é gratuito para uso comercial desde a compra pela Webflow, sob a licença própria da GreenSock (não é uma licença OSI).

**Etapa.** 7. Filme: letreiro cinético (SplitText), morfose de logo (MorphSVG), linhas do tempo encadeadas.

**Instalação.** Cinco das oito (as de rolagem e de React não servem para filme):

```bash
npx skills add https://github.com/greensock/gsap-skills -g -a claude-code -y \
  --skill gsap-core gsap-timeline gsap-plugins gsap-utils gsap-performance
```

**Uso típico.** No nosso motor, a linha do tempo nasce pausada e é posicionada pelo tempo do filme, nunca tocada:

```js
const tl = gsap.timeline({ paused: true });
tl.from(split.chars, { yPercent: 110, stagger: 0.03, ease: 'expo.out', duration: 0.5 }, wt('agora'));
export function frame(t) { tl.seek(t, false); }
```

**Quando não usar.** Nunca deixe o GSAP tocar em tempo real (`play()`, `repeat: -1`, ticker): quebra a função pura do tempo. Não carregue o GSAP de CDN na hora do render: copie o arquivo para o projeto.

### threejs-skills

**O que é.** Treze skills de three.js de CloudAI-X ([cloudai-x/threejs-skills](https://github.com/cloudai-x/threejs-skills), atualizadas em 19/10/2026) com a API atual (r186) e uma lista de erros comuns de versões antigas (`RGBELoader` virou `HDRLoader`, `Clock` deu lugar a `Timer`).

**Licença.** MIT.

**Etapa.** 7. Filme 3D e 6. Look-dev 3D.

**Instalação.** Onze das treze (sem React Three Fiber e interação):

```bash
npx skills add https://github.com/cloudai-x/threejs-skills -g -a claude-code -y \
  --skill threejs-fundamentals threejs-geometry threejs-materials threejs-lighting threejs-textures \
          threejs-shaders threejs-postprocessing threejs-animation threejs-loaders threejs-performance \
          threejs-asset-pipeline
```

**Uso típico.** O agente as carrega sozinho ao mexer em `lib/3d/` ou em `props.js`.

**Quando não usar.** As skills empurram para `WebGPURenderer` e TSL. O nosso pipeline é WebGL 2 com acumulação de amostras (capítulo 11): não migre no meio de um filme. Quando a skill e o capítulo 11 discordarem, vale o capítulo 11. O projeto usa three 0.187; a skill mira 0.186, diferença pequena.

### rembg

**O que é.** Remoção de fundo por Daniel Gatis ([danielgatis/rembg](https://github.com/danielgatis/rembg), cerca de 26 mil estrelas), com vários modelos: `u2net`, `u2netp` (leve), `isnet-general-use`, `birefnet-general`, `birefnet-portrait`, `sam`.

**Licença.** MIT no código; os modelos têm licenças próprias (U²-Net Apache-2.0, BiRefNet MIT).

**Etapa.** 6. Look-dev e 7. Filme: recortar uma foto de produto ou de pessoa para entrar numa cena, ou uma sequência de quadros (`rembg p`) para um recorte em movimento.

**Instalação.**

```bash
uv tool install --force --python 3.12 "rembg[cli,cpu]"
```

O extra `cpu` traz o onnxruntime; sem ele o comando instala, mas falha ao rodar.

**Uso típico.**

```bash
rembg i -m birefnet-general produto.jpg produto.png
ffmpeg -i pessoa.mp4 quadros/%05d.png && rembg p -m birefnet-portrait quadros/ recortes/
```

Teste: um quadro 1080×1920 com o modelo leve `u2netp` (4,6 MB) em cerca de 60 s, incluindo o download; o recorte ficou aproveitável no objeto principal e fraco nos textos desfocados. Para produção, `birefnet-general` (cerca de 1 GB, mais lento e bem melhor).

**Quando não usar.** Em logo ou interface: venha do vetor e do código. Em vídeo longo com cabelo e movimento: o recorte quadro a quadro treme; prefira gravar com fundo controlado.

### Remotion

**O que é.** Framework para fazer vídeo com React ([remotion-dev/remotion](https://github.com/remotion-dev/remotion), cerca de 77 mil estrelas, versão 4.0.548 de 30/11/2026). Cada quadro é um componente React em função de `useCurrentFrame()`; o render abre o Chromium, captura e codifica. Tem render na nuvem (Lambda e Cloud Run), legendas (`@remotion/captions`), three.js via React Three Fiber (`@remotion/three`) e um estúdio de prévia.

**Licença.** Própria. Grátis para pessoas físicas e empresas de até 3 pessoas. Acima disso, licença de empresa: "Creators" a US$ 25 por mês por assento, ou "Automators" a US$ 0,01 por render com mínimo de US$ 100 por mês.

**Skills.** [remotion-dev/skills](https://github.com/remotion-dev/skills) (MIT): `remotion-best-practices` e outras doze. Nesta máquina elas existem só dentro de outro projeto; para usá-las no repositório da Fábrica, instale no nível de usuário com `npx skills add remotion-dev/skills -g -a claude-code -y`.

**Etapa.** 7. Filme, como motor alternativo para modelos guiados por dados.

**Instalação e teste.**

```bash
npm i remotion @remotion/cli react react-dom
npx remotion render src/index.ts Teste out/teste.mp4 --crf 16 --concurrency 2
```

Teste: 2 s, 1080×1920, 60 fps, 120 quadros, H.264 yuv420p, em 33,5 s no total (empacotamento incluído).

**Quando não usar.** Para o 3D fotorrealista: a acumulação de 192 a 768 amostras por quadro do `lib/3d` não cabe no ciclo de render do React sem reescrever o pipeline. Quando a equipe passar de 3 pessoas sem licença. Quando o filme já existe em HTML e JS puros: portar para React é reescrever tudo.

### HyperFrames

**O que é.** O "escreva HTML, renderize vídeo" da HeyGen ([heygen-com/hyperframes](https://github.com/heygen-com/hyperframes), cerca de 95 mil estrelas, CLI 0.10.10 publicada em 03/12/2026, versões quase diárias). Uma composição é um HTML com elementos marcados por `data-start` e `data-duration` e uma linha do tempo GSAP pausada registrada em `window.__timelines`. O render busca cada quadro pelo número (`floor(quadro) / fps`), captura de forma atômica e codifica com FFmpeg. Adaptadores para GSAP, three.js, Lottie, Anime.js, WAAPI e CSS. Ferramentas que conversam com o nosso método: `check`, `snapshot`, `measure` (cortes, curvas, movimento de um vídeo), `diff` (render contra o original, quadro a quadro), `audio`, `beats`, `--batch` (um MP4 por linha de variáveis) e `--docker` (Chromium, fontes e codificador fixos).

**Licença.** Apache-2.0 no motor. Alguns recursos são pagos (HyperFrames Pro: `reverse`, modelos de estilo, render na nuvem).

**Etapa.** 7. Filme, como motor alternativo; 2. Referências (`measure`) e 9. Crítica (`diff`, `snapshot`).

**Instalação.**

```bash
npx hyperframes init meu-filme --resolution portrait --skip-skills --non-interactive
```

Pede Node 22.19 ou mais novo. Sem `--skip-skills`, o `init` instala skills por conta própria.

As skills: o caminho oficial é `npx skills add heygen-com/hyperframes`, mas o repositório é pesado e o clone estourou o tempo do instalador nesta conexão. O que funcionou foi um clone parcial só das duas pastas, instalado pelo mesmo instalador:

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/heygen-com/hyperframes /tmp/hf-skills
git -C /tmp/hf-skills sparse-checkout set skills/hyperframes skills/hyperframes-cli
npx skills add /tmp/hf-skills -g -a claude-code -y --skill hyperframes hyperframes-cli
```

Para atualizar, repita os três comandos. Não rode `npx hyperframes skills update` sem nomes: ele instala mais quatro skills "core" (registro, mídia, `reverse-any-video`, que é Pro, e amostragem de estilo).

**Uso típico.**

```bash
npx hyperframes lint
npx hyperframes render -f 60 --crf 16 -o renders/filme.mp4
npx hyperframes render --batch variacoes.json      # um vídeo por linha
```

**Testes.** GSAP: 2 s, 1080×1920, 60 fps em 9,4 s com 2 processos. three.js (cena desenhada no evento `hf-seek`): 2 s a 60 fps em 8,0 s com 1 processo; dois renders seguidos deram quadros idênticos byte a byte (`framemd5`). O evento `hf-seek` aceita `e.detail.waitUntil(promessa)`, o que permite, em tese, ligar a nossa acumulação de amostras por quadro dentro dele (não testado).

**Armadilhas vistas no teste.** Composição sem linha do tempo GSAP precisa de `data-no-timeline` na raiz, senão cada render espera 45 s à toa. O modelo do `init` carrega o GSAP de CDN: copie para `assets/`. As skills pedem para mandar um "aviso de uso" à HeyGen no início de cada sessão (pode recusar), e o lançador delas roda sempre a versão mais nova do npm.

**Quando não usar.** Para o 3D da casa enquanto a acumulação não estiver portada e medida. Para recursos Pro sem decisão de custo. Quando um filme depende de `vo.json` e `wt()`: dá para ler o `vo.json` na composição, mas isso precisa ser escrito (não existe pronto).

## 16.6 Orquestração

### OpenMontage

**O que é.** "Sistema de produção de vídeo agêntico" de código aberto ([calesthio/OpenMontage](https://github.com/calesthio/OpenMontage), lançado em junho de 2026, cerca de 85 mil estrelas, sem versão publicada). Transforma o agente de código em estúdio: pesquisa, roteiro, geração de imagem e vídeo, edição e composição, com Remotion e HyperFrames como motores, FFmpeg no acabamento, WhisperX, rembg, Piper TTS e dezenas de APIs opcionais (FAL, Kling, Runway, HeyGen, Suno, ElevenLabs, Pexels).

**Licença.** AGPL-3.0.

**Etapa.** Nenhuma diretamente. Vale como leitura de orquestração: proposta com escolha de motor travada antes da produção, contratos testáveis por etapa, governança de troca silenciosa de ferramenta.

**Por que não foi instalado.** A licença AGPL não combina com o repositório MIT: copiar código de lá obriga a relicenciar. O `make setup` cria um ambiente Python grande, roda `npm install` num compositor Remotion e copia um `.env` com espaço para mais de dez chaves. E o projeto ainda está amadurecendo (centenas de pull requests abertos, sem versão estável).

**Instalação, se for estudar.** `git clone https://github.com/calesthio/OpenMontage` numa pasta fora do repositório, sem `make setup`, só para leitura.

**Quando não usar.** Como dependência ou fonte de código da Fábrica. Para vídeo generativo no corte principal, que o método evita por princípio (capítulo 9.6).

## 16.7 Recomendação de arquitetura: qual motor fica como principal

**Recomendação:** o nosso Chromium quadro a quadro continua como motor principal. O HyperFrames entra como segundo motor, para motion design 2D com GSAP e para lotes de variações. O Remotion fica fora do caminho principal.

Os critérios, um a um:

| Critério | Nosso motor (Playwright + `lib/cena.js` + `lib/3d`) | HyperFrames | Remotion |
|---|---|---|---|
| Render determinístico a 60 fps | Sim: `seek(t)` por quadro, função pura do tempo | Sim, e medido: dois renders com quadros idênticos; captura atômica; `--docker` fixa Chromium e fontes | Sim, por `useCurrentFrame()`; exige disciplina com efeitos do React |
| 3D com three.js | O mais forte: acumulação de 192 a 768 amostras por quadro (lente, movimento, sombra suave) | Adaptador pronto; a acumulação teria de ser portada para `hf-seek` com `waitUntil` | Por React Three Fiber; a acumulação vira reescrita |
| GSAP | Cabe com `tl.seek(t)`, mas não é nativo | Nativo: é o modo padrão de animar | Possível, mas fora do modo React |
| Legenda presa à palavra | Já feita: `vo.json`, `wt()`, corte 2 quadros antes, impacto no início audível | Tem orientação de legenda e transcrição, sem as nossas regras | `@remotion/captions` pronto, sem as nossas regras |
| Lote de dezenas de vídeos | `variante.py` e fila; um render pesado por vez | `--batch` por linhas, processos paralelos, nuvem paga | `inputProps`, Lambda; custo de licença por render acima de 3 pessoas |
| Custo e licença | MIT, nosso | Apache-2.0; extras pagos opcionais | Grátis até 3 pessoas |
| Risco | Manutenção é nossa | Projeto muito novo e com versões diárias: fixe a versão | Estável, mas tudo em React |

**Por que não trocar o principal.** O que torna o filme de referência (`exemplos/bancada/`) "de estúdio" é a acumulação por quadro do `lib/3d` e as regras de tempo amarradas ao `vo.json`. Nenhum dos dois motores entrega isso pronto. Trocar hoje seria reescrever o diferencial para ganhar recursos que dá para trazer por partes.

**Por que o HyperFrames, e não o Remotion, como segundo motor.**

1. É HTML, CSS e JS como o nosso. Um filme 2D nosso vira composição sem trocar de linguagem, e o caminho inverso também existe.
2. O GSAP é nativo, com as skills oficiais já instaladas.
3. O `--batch` resolve variações de texto, cor e formato sem script nosso.
4. `measure`, `diff` e `snapshot` reforçam a engenharia reversa e a crítica.
5. Apache-2.0, sem custo por render.

**Trade-offs que pesam contra o HyperFrames.** A CLI muda quase todo dia: fixe a versão no `package.json` (`hyperframes@0.10.10`) e só atualize com teste. Parte dos recursos é paga e as skills puxam para o ecossistema da HeyGen (estúdio, nuvem, aviso de uso). Com 16 GB de RAM, cada processo de render é um Chromium: em lote, use `-w 2` e `--batch-concurrency 1`, e não rode junto com um render 3D.

**Próximos passos sugeridos, nesta ordem.**

1. Um adaptador `vo.json` para HyperFrames: ler os tempos das palavras e expor `wt()` dentro da composição, com o corte 2 quadros antes e o impacto no início audível.
2. Uma prova de conceito da acumulação do `lib/3d` dentro de `hf-seek` com `waitUntil`, medindo tempo por quadro e igualdade byte a byte contra o render atual de um trecho de 2 s da bancada.
3. Se os dois passarem, migrar o motor 2D (`lib/cena.js`) para composições HyperFrames e manter o `lib/3d` como está, chamado pelo mesmo `seek(t)`.
4. O Remotion só volta à mesa se aparecer um caso de produto com modelos React guiados por dados em escala de nuvem.

## 16.8 O que ficou instalado nesta máquina

| Item | Onde |
|---|---|
| `rembg` 2.0.88, `demucs` 4.1.0, `cmake` 4.5.1 | `~/.local/bin`, pela `uv tool` |
| `whisper-cli` (whisper.cpp, commit `1978877`, Metal) | `~/.local/bin`; código em `~/.local/src/whisper.cpp` |
| Modelo `ggml-large-v3-turbo-q5_0.bin` | `~/.local/share/whisper.cpp/models` |
| Modelo `u2netp` do rembg | `~/.rembg/models` |
| Skills: canvas-design, gsap-core, gsap-timeline, gsap-plugins, gsap-utils, gsap-performance, onze de three.js, emil-design-eng, choreograph, animation-vocabulary, hyperframes, hyperframes-cli, hallmark, reanimate | `~/.claude/skills` |
| HyperFrames e Remotion | Sem instalação global; rodam por `npx` ou dentro de cada projeto |
| MediaPipe | Sem instalação global; ambiente do uv criado sob demanda pelo script |

---

[← 14. Estudo de caso](14-estudo-de-caso-a-bancada.md) · [Índice](README.md)
