# Handoff: gerar um criativo em vídeo com a Fábrica de Criativos

Para uma sessão nova (Claude Code ou outro agente) produzir **qualquer** anúncio em vídeo no nível do filme de divulgação deste repositório, sem repetir os erros já resolvidos. Este documento é o mapa: o conteúdo de cada etapa está nos capítulos de `docs/`.

## 1. Onde está tudo

| O quê | Onde |
|---|---|
| Repositório local (fonte da verdade) | `~/Projetos/FilipeMolinariMoura/fabrica-de-criativos` |
| GitHub (público) | `github.com/FilipeMolinariMoura/fabrica-de-criativos` |
| Manual | `docs/README.md` (índice) e `docs/01` a `docs/17`: engenharia reversa (15), stack ampliada (16), entonação (17) |
| Skills | `skills/fabrica` (nossa) e `skills/terceiros.json`; instale com `node fabrica.mjs skills` |
| Guia em PDF | `dist/Fabrica-de-Criativos.pdf` (fonte: `ebook/miolo.html`, gerar com `node ebook/build.mjs`) |
| Comandos | `node fabrica.mjs ajuda` (todas as plataformas) e o cabeçalho do `Makefile` (macOS e Linux) |
| Motor de vídeo (skill motion-reel) | `vendor/motion-reel/skills/motion-reel` e `skill/` |
| Motor 2D | `lib/cena.js` (capítulo 6) |
| Motor 3D fotorrealista | `lib/3d/` (capítulo 11) |
| Logo 3D no After Effects | `ae/logo3d/` (`run_all.sh` roda as etapas 01 a 08 por `osascript`) |
| Modelos em branco | `templates/` (briefing, roteiro, referências, quadros de estilo, crítica, checklist de entrega) |
| Chaves | `.env` na raiz (modelo em `.env.example`). Nunca no chat, nunca no git |

**Exemplos de referência (o nível a alcançar):**

- `exemplos/bancada/`: anúncio 3D fotorrealista de 35 s. É o padrão de qualidade. O making-of completo está em `docs/14-estudo-de-caso-a-bancada.md`.
- `exemplos/divulgacao/`: o vídeo de divulgação do próprio repositório.
- `exemplos/demo/`: o exemplo 2D mínimo (`npm run demo`).

**Trabalho de cliente** fica em `criativos/<nome>/`, que está fora do git por `.gitignore`, ou numa pasta própria fora do repositório. Material de cliente (roteiro, marca, voz, telas) **nunca** entra no repositório público.

## 2. Leia antes de começar

Nesta ordem. Cada um leva poucos minutos.

1. `docs/01-metodo.md`: as 10 etapas e as regras de tempo (corte, frase, impacto).
2. `docs/14-estudo-de-caso-a-bancada.md`: como as etapas viraram um filme de verdade.
3. `docs/08-qualidade-e-solucao-de-problemas.md`: a rubrica, a especificação de entrega e a tabela de problemas conhecidos.
4. O capítulo do motor escolhido: `docs/06-tecnicas-de-motion.md` (2D) ou `docs/11-3d-fotorrealista.md` (3D).
5. `docs/12-voz-dirigida.md` e `docs/13-som.md`, antes de mexer em voz e trilha.
6. `docs/09-pesquisa-de-referencias.md` e `docs/10-look-dev.md`, antes de propor o visual.
7. `docs/15-engenharia-reversa.md`, se o pedido é "fazer igual a este anúncio"; `docs/17-entonacao.md`, para medir e acertar a entonação da voz; `docs/16-stack-ampliada.md`, para as ferramentas e skills extras.

## 3. O fluxo, com os pontos de parada

Os pontos marcados com **PARE** são onde a sessão mostra o material e espera o "ok" antes de seguir.

| # | Etapa | Como | Saída |
|---|---|---|---|
| 0 | Ambiente | `npm run verificar` | Tudo com ✔ |
| 1 | Briefing | `templates/briefing.md`: produto, público, objetivo, formato (9:16, 1:1 ou 16:9), duração, CTA, marca | `briefing.md` |
| 2 | Referências | 3 a 5 filmes de referência lidos quadro a quadro (cap. 9) | `referencias.md` |
| 3 | Roteiro | `templates/roteiro.json`; gancho em 1,5 s; nenhum número sem fonte (cap. 7) | **PARE**: roteiro aprovado |
| 4 | Voz | Amostras curtas de tom primeiro (`make voz-amostras`), depois o roteiro inteiro dirigido (`make voz-dirigida`), filtro às cegas (`make avaliar`) | **PARE**: a pessoa aprova de ouvido |
| 5 | Narração no tempo | `uv run scripts/vo_montar.py <filme> voz/<id>/<tomada>.wav` grava `vo.json` com o tempo de cada palavra | `vo.json` |
| 6 | Look-dev | 3 ou 4 quadros de estilo e um teste de movimento de 4 s (cap. 10) | **PARE**: quadros aprovados |
| 7 | Filme | `npm run novo -- <id> "Título"`; tudo preso às palavras com `wt()`; um piloto completo antes de escalar | `film.js` |
| 8 | Som | `npm run audio -- <filme>`: trilha, efeitos e mixagem a −14 LUFS (cap. 13) | `audio/mix.wav` |
| 9 | Crítica | Rodadas do construtor, depois dois críticos independentes (imagem; montagem e som) com a rubrica. Saída: tudo ≥ 8, no mínimo 3 rodadas (cap. 8) | `docs/critica.md` do filme |
| 10 | Prévia | `npm run previa -- <filme>` (30 fps) | **PARE**: mande a prévia, espere o "pode montar o final" |
| 11 | Final | `npm run final -- <filme>` (60 fps) e `npm run checar -- entrega/finais/<arquivo>.mp4` | MP4 que passa no `checar` |
| 12 | Variações | Cor, estilo e voz: `uv run scripts/variante.py` (2D) | Arquivos com sufixo |

Testes rápidos sem refazer tudo: `npm run previa -- <filme> --de 10 --ate 15 --spp 24 --sem-audio`. Folha de contato: `npm run contato -- <filme>`.

## 4. A régua de qualidade

- **8 = eu colocaria no ar. 10 = não distingo de um filme de produto de estúdio.** Nada sai abaixo de 8 em nenhum critério da rubrica (capítulo 8.2).
- **Quem constrói não aprova sozinho.** Os críticos são agentes novos, sem a conversa da construção, e devolvem ajustes **em número**.
- **Julgue no movimento.** Além da folha de contato, uma folha a 4 quadros por segundo e um render rápido em movimento (640 px, 10 fps). Quadro parado esconde filme com cara de slides.
- **Gancho:** ação visível em até 0,5 s e ideia clara em 1,5 s. Se o começo arrasta, corte a "chegada".
- **Entrega 9:16:** 1080×1920, 60 fps, H.264 yuv420p CRF 16, AAC −14 LUFS (±1), pico ≤ −1 dBTP.
- **Entrega para apresentação:** 1920×1080 a 60 fps, uma cópia 1280×720 para o celular, PDF e PPTX com o vídeo embutido. O PDF sai das imagens dos slides, nunca do "imprimir em PDF" do navegador.

## 5. Regras que não se quebram

**De tempo e montagem**

- Nada em segundo fixo: tudo começa numa palavra do `vo.json`.
- A imagem e a legenda não mudam no meio da frase. Os tempos vêm do `vo.wav` final.
- O corte vai dois quadros antes da palavra. O impacto vai no início **audível** dela (`t0` do Whisper + 0,10 s, ou a energia medida).
- O filme é função pura do tempo: sem `Math.random`, `setTimeout` ou estado entre quadros.

**De imagem**

- Só a interface e a marca reais do produto. Nunca invente tela.
- O logo vem do vetor (SVG), nunca do PNG.
- Uma fonte de título, uma de interface e uma cor de destaque. Contraste de legenda ≥ 4,5:1.
- Nada de título centralizado sobre degradê e de tudo entrando com fade.
- Algo novo na tela a cada 2 a 4 segundos.

**De processo**

- A prévia vai antes do final, sempre.
- **Um render pesado por vez.** Agentes em paralelo testam com 16 amostras ou menos; o render de verdade roda em fila. Cuide da memória e da GPU da máquina.
- Confira a data do arquivo de saída antes de revisar: um comando que falha calado deixa o MP4 antigo no lugar.
- Mande o vídeo assim que ele existir. Não segure o resultado para fazer um resumo longo.
- Voz se aprova **de ouvido**. Nota perfeita no filtro às cegas não basta.

**Do repositório**

- Commits e PRs **sem** nenhuma linha de coautoria ou de atribuição a IA (`Co-Authored-By`, "Generated with...").
- Nada de material de cliente no repositório público.
- Chaves só no `.env`.
- Commit e push só com o "ok" do dono do repositório.

## 6. Armadilhas mais caras

A lista completa está no capítulo 8.7. Estas custaram mais tempo:

| Armadilha | Saída |
|---|---|
| ElevenLabs v3 engole a última letra de uma sigla no fim da frase | Gere com uma palavra a mais no fim e corte no silêncio |
| Afirmação termina subindo, como pergunta | Quebre a frase ou gere frase a frase |
| Português com melodia de inglês | `language_code: "pt"` e direção com marcações |
| PDF com caixas cinzas no iPhone ou no WhatsApp | PDF montado das imagens PNG dos slides |
| Furos de letra preenchidos no logo 3D | SVG em coordenadas absolutas e furos pela regra par-ou-ímpar (cap. 11.6) |
| After Effects sem desfoque de movimento no 3D | `comp.renderer = "ADBE Advanced 3d"` (é o 3D Clássico) |
| Peça girada ao ligar a um nulo no After Effects | `setParentWithJump` no lugar de `.parent =` |
| Diálogo "Salvar como" travando o script do After Effects | Salvar o `.aep` por script no início e `app.beginSuppressDialogs()` |
| `ffmpeg $FLAGS` não faz nada no zsh | Opções direto no comando, ou `${=FLAGS}` |
| Renders 3D em paralelo estourando o tempo limite | Um por vez |

## 7. Como o dono do repositório trabalha

- Responde rápido e em português. Prefere ver o resultado a ler o relatório.
- Aprova voz de ouvido: mande primeiro amostras curtas de tom (gancho e CTA) e só então o roteiro inteiro.
- Quer a prévia antes do final e o vídeo enviado assim que existe.
- Gosta de ver o After Effects trabalhando na janela aberta. Os scripts não podem abrir diálogos.
- É econômico com tokens e com a máquina: execuções enxutas, uma coisa pesada por vez, e revisão do lote inteiro no fim.
- Pede nível "estúdio" (filme de lançamento de SaaS, 3D fotorrealista). Visual "cru" ou de modelo pronto volta.

## 8. Prompt para abrir uma sessão nova

```text
Leia ~/Projetos/FilipeMolinariMoura/fabrica-de-criativos/HANDOFF.md e siga o método da
Fábrica de Criativos. Quero um anúncio em vídeo para <produto/URL>, formato <9:16 | 16:9>,
<duração> s, CTA "<CTA>". Material do cliente fica em criativos/<id>/ e não vai para o git.
Comece pelo briefing e pelas referências, e pare para eu aprovar o roteiro.
```
