<div align="center">

[English](README.md) · **Português (Brasil)**

<img src="assets/brand/readme-banner.png" width="100%" alt="Adwright: a fábrica de criativos com IA">

**A fábrica de criativos com IA.** Diga em português comum qual anúncio você quer; o Adwright escreve, dubla, monta, confere e entrega o vídeo vertical.

[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Version 5.0.0](https://img.shields.io/badge/version-5.0.0-5B3DF5.svg)](CHANGELOG.md)
[![Claude Code plugin](https://img.shields.io/badge/Claude%20Code-plugin-D97757.svg)](.claude-plugin/plugin.json)
[![Claude.ai skills](https://img.shields.io/badge/Claude.ai-skills-D97757.svg)](scripts/skill_zip.mjs)
[![OpenAI Codex](https://img.shields.io/badge/OpenAI-Codex%20%26%20ChatGPT-10A37F.svg)](gpt/README.md)
[![CI](https://github.com/FilipeMolinariMoura/adwright/actions/workflows/ci.yml/badge.svg)](https://github.com/FilipeMolinariMoura/adwright/actions/workflows/ci.yml)

<img src="exemplos/divulgacao/preview/divulgacao.gif" width="300" alt="Anúncio vertical feito com o Adwright">

*Adwright* = um "wright" de criativos (quem fabrica, como em playwright). Em inglês: the AI creative factory.

</div>

## Por que

- **Sem jargão.** Você conversa, o agente faz três perguntas simples, escolhe o caminho e faz o trabalho.
- **Todo quadro é código, preso à palavra falada.** Cortes, legendas, efeitos e batidas caem no começo audível da palavra: mudou o roteiro, o filme se reorganiza.
- **Qualidade medida, não opinada.** Portões numéricos de voz, som, tela e crítica decidem o que vai ao ar.

## Use em qualquer lugar

Escolha a sua ferramenta. Em todas, você só pede o anúncio em linguagem comum.

| Onde | Como instalar | Depois |
|---|---|---|
| **Claude Code** (plugin) | `/plugin marketplace add FilipeMolinariMoura/adwright` e depois `/plugin install adwright@adwright` | Digite `/adwright:comecar` ou peça o anúncio |
| **Claude.ai** (zips de skill) | Rode `node scripts/skill_zip.mjs`. Ele grava `dist/skills-zip/<skill>.zip`. Em Customize > Skills, envie os zips e ative | Peça o anúncio no chat; as etapas de código precisam do Claude Code ou do Codex no seu computador |
| **OpenAI Codex** | `node fabrica.mjs skills --codex` liga as skills em `~/.agents/skills`; reinicie o Codex. O [`AGENTS.md`](AGENTS.md) da raiz traz as regras | Peça o anúncio no Codex |
| **ChatGPT** (GPT personalizado) | Siga o [`gpt/README.md`](gpt/README.md): gere os arquivos de conhecimento e cole as instruções | O GPT planeja, escreve roteiro e critica; o render roda no Claude Code ou no Codex |
| **Clone local** | `git clone https://github.com/FilipeMolinariMoura/adwright.git`, depois `cd adwright`, `npm install`, `node fabrica.mjs verificar` | `node fabrica.mjs demo` para o exemplo grátis |

## É só conversar

Você não precisa saber o que é terminal, chave ou MCP. A skill [`comecar`](skills/comecar/SKILL.md) roda primeiro: detecta o seu computador, as chaves do `.env` (só os nomes) e os conectores da sessão, pergunta só o que ainda falta (o que você quer, o que já tem, quais contas usa, grátis ou pago), propõe um caminho numa frase e segue. Nunca pede chave no chat.

```text
Você:     Quero um anúncio da minha assinatura de café.
Adwright: Boa. Três perguntas rápidas. Qual o objetivo (primeira compra?),
          o que você já tem (logo, fotos do produto?) e usa ElevenLabs,
          Canva ou conta de anúncios? Já vi o Canva conectado aqui.
Você:     Primeira compra. Tenho logo e 3 fotos. ElevenLabs não.
Adwright: Então sugiro o caminho grátis: voz grátis, 20 s, 9:16. Vou parar
          duas vezes: para você aprovar o roteiro e para ouvir a voz.
          Posso começar?
Você:     Pode.
```

### Comandos de barra (Claude Code)

| Comando | O que faz |
|---|---|
| `/adwright:comecar` | começa por aqui: perguntas simples, detecta máquina, chaves e conectores, propõe caminho grátis ou pago |
| `/adwright:anuncio` | cria um anúncio novo a partir de uma ideia |
| `/adwright:igual` | faz um anúncio no estilo de um vídeo que você viu, sem copiar marca nem palavras |
| `/adwright:lote` | faz vários vídeos de um modelo aprovado, mudando uma coisa por vez |
| `/adwright:voz` | cuida só da voz: roteiro dirigido, amostras de tom, tomadas e nota |
| `/adwright:revisar` | revisa um vídeo pronto com dois críticos independentes e faz uma rodada de correção |
| `/adwright:entregar` | prepara e confere o arquivo final: formato, volume, zonas seguras, pacote |

### Subagentes

- [`construtor-de-filme`](agents/construtor-de-filme.md): monta um filme completo a partir do roteiro e da voz aprovados; nunca aprova o próprio trabalho.
- [`construtor-de-variacao`](agents/construtor-de-variacao.md): executor barato que faz uma variação, só dentro da própria pasta e atrás da trava de render.
- [`critico-imagem`](agents/critico-imagem.md): crítico independente de imagem: realismo, composição, tipografia, acabamento; notas de 1 a 10.
- [`critico-som`](agents/critico-som.md): crítico independente de som e edição: gancho, ritmo, história sem som, CTA; notas de 1 a 10.
- [`diretor-de-voz`](agents/diretor-de-voz.md): dirige e mede a narração e escolhe duas finalistas para você ouvir.

## Guia passo a passo

Primeira vez aqui? Siga os passos em ordem. Cada passo abre e fecha, e a página continua curta. Os comandos rodam da pasta do projeto.

<details>
<summary><b>1. Instalar</b></summary>

**Você precisa de:** Node.js 20 ou mais novo, npm, FFmpeg, uv (roda os scripts em Python), Chromium (o `npm install` instala) e Whisper (para os tempos das palavras). Uma placa de vídeo com WebGL ajuda no 3D, mas o exemplo 2D roda sem ela.

**Instalar tudo de uma vez (opcional):** os scripts de [`instalar/`](instalar/) preparam as ferramentas: `instalar/macos.sh`, `instalar/linux.sh` ou `instalar\windows.ps1`.

**Depois confira tudo:**

```bash
npm install
node fabrica.mjs verificar
```

Cada linha mostra um visto (ok) ou uma cruz (falta). A linha com cruz diz como resolver. Resolva e rode `verificar` de novo. Há mais casos no [docs/08](docs/08-qualidade-e-solucao-de-problemas.md).

**Caminho grátis ou pago?**

| | Caminho grátis | Caminho pago |
|---|---|---|
| Voz | Kokoro, roda na sua máquina | ElevenLabs (voz de estúdio, dirigida) ou Fish Audio |
| Chaves no `.env` | nenhuma | `ELEVENLABS_API_KEY`, `FISH_API_KEY` |
| Serve para | aprender, testar, rascunhos | anúncios que vão para mídia paga |

Comece grátis. Pegue uma chave só quando quiser uma voz com mais emoção, ou a sua própria voz clonada. Para usar chaves, copie o [`.env.example`](.env.example) para `.env` e preencha só o que for usar. O `.env` nunca vai para o git. Detalhes: [docs/03](docs/03-trilha-gratuita.md) (grátis) e [docs/04](docs/04-trilha-paga.md) (pago).

</details>

<details>
<summary><b>2. Seu primeiro vídeo em 10 minutos</b></summary>

```bash
node fabrica.mjs demo
```

Isso monta o exemplo 2D do começo ao fim: voz grátis, música, efeitos, mixagem e render. Na primeira vez demora, porque baixa o modelo de voz (cerca de 1 GB). Nas próximas é rápido.

**Onde sai o arquivo:** `entrega/previas/demo-previa.mp4` (prévia a 30 fps).

**O que olhar:**
- O primeiro segundo: algo se mexe logo?
- Palavras e cenas: cada uma aparece quando a voz fala?
- Texto: dá para ler, e está longe da parte de baixo da tela?
- Som: voz clara, música por baixo, nada cortado no fim.

Os arquivos-fonte deste vídeo ficam em [`exemplos/demo/`](exemplos/demo/). Você vai editar arquivos como esses no passo 6.

</details>

<details>
<summary><b>3. Seu primeiro anúncio com o Claude Code</b></summary>

Instale as skills uma vez (`node fabrica.mjs skills`, ou o plugin de Use em qualquer lugar). Depois abra o Claude Code na pasta do projeto e peça em linguagem natural. A skill `adwright` lê a sua intenção e escolhe o caminho. Três exemplos, um por intenção:

**Anúncio novo, sem referência**

```text
Faz um anúncio de 20 segundos para a minha assinatura de café. Público: quem trabalha em casa. Objetivo: primeira compra. CTA: "Peça sua primeira caixa grátis".
```

**Igual a um vídeo de referência**

```text
Faz igual a este vídeo: ref/anuncio-1.mp4. Mesmo ritmo e mesma estrutura, mas para a minha assinatura de café. Sem copiar as palavras.
```

**Lote**

```text
Aprovei o anúncio do café. Faz 10 versões: 5 dores vezes 2 ganchos.
```

**O que a skill pergunta (numa rodada só):** produto e público, objetivo e plataforma, duração, CTA, telas/logo/cores reais, referências e quem aprova. Se não souber, responda "você escolhe". Ela assume 9:16, 1080x1920, 15 a 30 s e voz em português do Brasil. O formulário está em [`templates/briefing.md`](templates/briefing.md).

**Os 4 pontos STOP.** Em cada um o agente mostra o material e espera. Nada avança até você dizer ok.

| STOP | O que você recebe | O que responder |
|---|---|---|
| 1. Roteiro | O roteiro, cena por cena, com o gancho | "ok", ou o que mudar (palavras, ordem, CTA) |
| 2. Tom | 4 a 7 amostras curtas de voz (cerca de 10 s), numeradas | O número de que mais gostou, ou "nenhuma, mais energia / mais calma" |
| 3. Quadros de estilo | Imagens paradas do visual, quando o visual é novo | "ok", ou o que mudar (cores, letra, clima) |
| 4. Prévia | O vídeo de prévia (30 fps) | "ok" para o final em 60 fps, ou uma lista de ajustes com o tempo de cada um |

Antes da entrega, dois críticos independentes revisam o filme. Nada sai com nota abaixo de 8 em qualquer critério. Mais sobre o caminho: [skills/adwright/SKILL.md](skills/adwright/SKILL.md).

</details>

<details>
<summary><b>4. Fazer igual a um vídeo de referência</b></summary>

1. Ponha os vídeos de referência numa pasta **fora do git**, por exemplo `criativos/<sua-marca>/ref/` (a pasta `criativos/` é ignorada pelo git). Uma gravação de tela do celular serve. Corte os primeiros quadros se mostrarem o fim do vídeo anterior.
2. Peça:

```text
Faz a engenharia reversa destes dois vídeos em criativos/<sua-marca>/ref/ e um clone fiel para o meu produto. Depois uma versão melhor.
```

3. A skill `engenharia-reversa` transforma cada vídeo em números: cortes, duração dos planos, primeira palavra, palavras por minuto, paleta, som. Ela escreve um relatório por vídeo. Depois escreve um molde de roteiro, faz o clone e compara lado a lado com a referência.
4. **STOP:** você aprova o clone antes de qualquer variação.
5. O roteiro passa por uma conferência de cópia: nenhuma sequência de 4 ou mais palavras igual à da referência.

Use a referência como guia de estrutura e ritmo, não para copiar palavras ou imagens. Detalhes: [skills/engenharia-reversa/SKILL.md](skills/engenharia-reversa/SKILL.md).

</details>

<details>
<summary><b>5. Voz</b></summary>

**Grátis:** o Kokoro roda na sua máquina. Sem chave, sem custo. O Fish Audio também tem um modelo grátis (pede `FISH_API_KEY`).

**ElevenLabs:** mais emoção e direção. Pede `ELEVENLABS_API_KEY` no `.env` e plano pago para anúncio. Veja o plano e os créditos com `node scripts/eleven.mjs conta`. Para ver o que seria enviado sem gastar nada, use `--dry-run`.

**Aprovar o tom (STOP 2):**
1. O agente gera 4 a 7 amostras curtas do gancho e do CTA.
2. Você ouve e diz o número de que mais gostou. Não peça descrição antes: ouça.
3. Só então ele gera a voz inteira, em 5 a 8 tomadas.
4. Você recebe duas finalistas e escolhe uma de ouvido.

A máquina filtra, o seu ouvido aprova. A nota nunca substitui a audição.

**O que significa a nota** (0 a 100):

| Medida | Bom |
|---|---|
| Nota | 85 ou mais |
| Fidelidade (a voz diz o que o roteiro diz) | 0,95 ou mais |
| Pronúncia | OK |
| Velocidade | 4,6 a 5,2 sílabas por segundo |
| Variação de tom | 13 a 16 semitons |

Abaixo de 85, a tomada é refeita. Não acelere a voz nem corte pausas para consertar. Detalhes: [skills/voz-dirigida/SKILL.md](skills/voz-dirigida/SKILL.md) e [docs/12](docs/12-voz-dirigida.md).

</details>

<details>
<summary><b>6. Ajustar o filme</b></summary>

Crie uma pasta de filme a partir do exemplo:

```bash
node fabrica.mjs novo meu-anuncio "Meu anúncio"
```

Ela cria `criativos/meu-anuncio/`. Estes arquivos são os mais importantes:

| Arquivo | O que guarda |
|---|---|
| `film.json` | título, duração, formatos, tempo do pôster |
| `film.js` | as cenas, em código: texto, cores, movimento |
| `roteiro.json` | as falas |

**Mudar um texto:** edite no `film.js` (o que aparece na tela) ou no `roteiro.json` (o que é falado). Se mudar uma palavra falada, refaça a voz. Se o filme pedir uma palavra que não é mais falada, o render para com `palavra "x" não encontrada`: atualize a palavra.

**Mudar um tempo:** as cenas são presas às palavras faladas (`wt('palavra')`), não a segundos fixos. Por isso uma voz nova reorganiza o filme. Para mover uma cena, troque a palavra a que ela está presa, ou o deslocamento que você passa. A duração total muda no `film.json` (`duration`).

**Teste só um trecho.** Não renderize o filme todo por uma mudança pequena:

```bash
node fabrica.mjs previa criativos/meu-anuncio --de 2 --ate 6
```

Isso renderiza só dos segundos 2 a 6. O arquivo ganha `_2-6s` no nome. Quando estiver bom, rode a prévia inteira:

```bash
node fabrica.mjs previa criativos/meu-anuncio
```

Outras opções: `--fps N`, `--saida ARQ.mp4`, `--sem-audio` (reusa o áudio que já existe). Veja todas com `node fabrica.mjs ajuda`.

</details>

<details>
<summary><b>7. Som e entrega</b></summary>

```bash
node fabrica.mjs audio criativos/meu-anuncio
node fabrica.mjs final criativos/meu-anuncio
node fabrica.mjs checar entrega/finais/meu-anuncio.mp4
```

- `audio` monta trilha, efeitos e mixagem, em -14 LUFS. Grava `audio/mix.wav` na pasta do filme.
- `final` renderiza em 60 fps para `entrega/finais/`. Faz o áudio antes, a menos que você passe `--sem-audio`.
- `checar` mede o arquivo.

**PASSA ou FALHA.** O `checar` imprime uma linha por arquivo. PASSA quer dizer que todos os itens estão dentro dos limites. FALHA lista os motivos entre parênteses (por exemplo tamanho errado, fps errado, volume fora). Corrija a causa e renderize de novo. Confira sempre a data do arquivo: um render que falhou deixa o MP4 antigo.

| Item | Limite |
|---|---|
| Tamanho | 1080x1920 (9:16) |
| Quadros | 60 fps no final, 30 fps na prévia |
| Vídeo | H.264, yuv420p |
| Áudio | AAC, -14 LUFS (mais ou menos 1), pico real no máximo -1 dBTP |

**Zonas seguras.** Os aplicativos cobrem parte da tela com botões e legendas. Mantenha o que importa longe deles:
- nada importante nos 380 px de baixo nem na faixa de cima;
- margem lateral de pelo menos 60 px;
- nenhum texto cortado na borda.

Para ver isso, rode `node fabrica.mjs contato criativos/meu-anuncio`, que faz uma folha de contato e uma folha de celular em `out/`. Outros formatos (16:9, cópia 720p para WhatsApp): [skills/entrega/references/formatos.md](skills/entrega/references/formatos.md).

</details>

<details>
<summary><b>8. Lote e variações: de 1 filme para 10</b></summary>

Só comece depois que o primeiro filme estiver aprovado.

1. Peça: "Faz 10 versões deste anúncio: 5 dores vezes 2 ganchos." Mude **uma coisa por vez** (dor, nicho, gancho).
2. O agente escreve um roteiro por combinação, com um id legível. E confere a cópia contra as suas referências.
3. **STOP:** você aprova uma amostra de 3 a 5 roteiros. Só então ele escreve o resto.
4. Uma pasta por filme: `node fabrica.mjs novo <id> "<título>"`. Cada filme escreve só dentro da própria pasta.
5. Os renders pesados rodam um de cada vez, para não brigarem pela máquina.
6. Uma amostra (3 a 5 filmes) vai para os críticos. Defeito na amostra é defeito do molde: conserte o molde e refaça os filmes.
7. Os finais vão para `entrega/finais/`. Confira cada um com `node fabrica.mjs checar`.

Para só fazer variantes técnicas de um filme pronto (tema escuro, outra voz), a skill usa `python3 scripts/variante.py`. Detalhes: [skills/variacoes-em-lote/SKILL.md](skills/variacoes-em-lote/SKILL.md).

</details>

<details>
<summary><b>9. Problemas comuns</b></summary>

Comece sempre por `node fabrica.mjs verificar`. Lista completa: [docs/08](docs/08-qualidade-e-solucao-de-problemas.md#87-solução-de-problemas).

| Sintoma | Causa | Solução |
|---|---|---|
| `ffmpeg` não encontrado | FFmpeg não instalado ou fora do PATH | macOS `brew install ffmpeg`; Ubuntu `sudo apt install ffmpeg`; Windows `winget install Gyan.FFmpeg` e abra um terminal novo |
| `node`, `npm` ou `uv` "não é reconhecido" logo depois de instalar | O terminal ainda usa o PATH antigo | Feche e abra um terminal novo |
| `verificar` diz que o WebGL não está disponível | O Chromium não conseguiu usar a placa de vídeo | Atualize o driver de vídeo. O exemplo 2D continua funcionando |
| Linux: o Chromium não abre | Faltam bibliotecas do sistema | `npx playwright install --with-deps chromium` |
| Erro de `espeak` na primeira voz | O espeak-ng não foi encontrado | macOS `brew install espeak-ng`; Ubuntu `sudo apt install espeak-ng` |
| A primeira voz demora muito | O uv está baixando o Python e o modelo de voz (cerca de 1 GB) | Espere uma vez. As próximas são rápidas |
| `whisper` não encontrado | O reconhecedor de fala não foi instalado | Apple Silicon `uv tool install mlx-whisper`; outros `uv tool install openai-whisper` |
| `vo.json: palavra "x" não encontrada` | O roteiro mudou e o filme ainda pede a palavra antiga | Atualize a palavra no filme |
| Cenas fora do lugar depois de trocar a voz | Tempos fixos em segundos | Prenda tudo às palavras com `wt()` |
| O vídeo acaba antes do cartão final | Mixagem antiga, mais curta que o filme | Refaça o áudio e depois renderize |
| O render não mudou o arquivo | O comando falhou e o MP4 antigo ficou | Confira a data do arquivo e a mensagem de erro |
| Afirmação termina subindo, como pergunta | Frase longa, a voz "se perde" | Quebre a frase, ou gere frase a frase |
| Erro de formato na ElevenLabs | 192 kbps não está no seu plano | Use `mp3_44100_128` |
| A cota acabou | Limite mensal | Confira com `node scripts/eleven.mjs conta` antes do lote |

</details>

<details>
<summary><b>10. Glossário mínimo</b></summary>

| Palavra | Significado |
|---|---|
| **Molde** | Estrutura de filme ou de roteiro que você reaproveita para fazer várias versões |
| **Prévia** | Versão rápida, a 30 fps, para conferir o filme antes do final |
| **Final** | O arquivo pronto, a 60 fps, para publicar |
| **LUFS** | Quão alto o filme inteiro soa. A meta é -14 LUFS, para as plataformas não mexerem no seu volume |
| **Pico real (dBTP)** | O instante mais alto. Fica em -1 dBTP ou menos, senão o som distorce |
| **Zona segura** | A parte da tela livre de botões e legendas dos aplicativos. Ponha ali o que importa |
| **STOP** | Uma pausa em que o agente mostra o material e espera o seu ok |
| **Crítica** | Revisão feita por quem não construiu o filme, com notas de 1 a 10. Mínimo 8 |

</details>

## Galeria

| | | |
|---|---|---|
| <img src="exemplos/demo/preview/demo.gif" width="220" alt="demo"> | <img src="exemplos/divulgacao/preview/divulgacao.gif" width="220" alt="divulgacao"> | <img src="exemplos/bancada/preview/bancada.gif" width="220" alt="bancada"> |
| [`demo`](exemplos/demo/) exemplo 2D, voz gratuita, roda em minutos | [`divulgacao`](exemplos/divulgacao/) filme de divulgação do projeto | [`bancada`](exemplos/bancada/) filme de produto 3D fotorrealista, 35 s, 60 fps |

## As 13 skills

| Skill | Frente | O que faz |
|---|---|---|
| [`comecar`](skills/comecar/SKILL.md) | primeiro passo | inventário em linguagem simples para leigos, detecta ambiente, chaves e conectores, propõe o caminho |
| [`adwright`](skills/adwright/SKILL.md) | porta de entrada | chama a `comecar` primeiro, lê a intenção e monta o caminho entre as skills |
| [`roteiro-e-copy`](skills/roteiro-e-copy/SKILL.md) | roteiro | gancho, estrutura, lote de roteiros e conferência de cópia |
| [`engenharia-reversa`](skills/engenharia-reversa/SKILL.md) | pesquisa | transforma um anúncio de referência em números, molde e clone fiel, depois numa versão melhor |
| [`voz-dirigida`](skills/voz-dirigida/SKILL.md) | voz | texto dirigido, tomadas em lote, régua de entonação, nota e pronúncia |
| [`edicao`](skills/edicao/SKILL.md) | edição | cortes presos às palavras, ritmo, legenda, câmera e gancho |
| [`motion-2d`](skills/motion-2d/SKILL.md) | imagem | tipografia cinética e cenas em canvas |
| [`3d-fotorrealista`](skills/3d-fotorrealista/SKILL.md) | imagem | filmes de produto fotorrealistas em three.js com path tracing |
| [`som`](skills/som/SKILL.md) | som | trilha, efeitos, sidechain e mixagem em −14 LUFS |
| [`critica-e-qualidade`](skills/critica-e-qualidade/SKILL.md) | qualidade | críticos independentes, rubricas, medidores e nota mínima 8 |
| [`variacoes-em-lote`](skills/variacoes-em-lote/SKILL.md) | escala | um molde para N filmes, com travas |
| [`identidade-visual`](skills/identidade-visual/SKILL.md) | marca | kit de marca, tokens e componentes |
| [`entrega`](skills/entrega/SKILL.md) | entrega | formatos por plataforma, zonas seguras e checagem final |

## Receitas por intenção

Comece pela `adwright`: ela lê o pedido e monta o caminho.

| Intenção | Sequência de skills |
|---|---|
| Anúncio novo, sem referência | roteiro-e-copy, voz-dirigida, (identidade-visual sem kit de marca), motion-2d ou 3d-fotorrealista, edicao, som, critica-e-qualidade, entrega |
| "Igual a este vídeo" / clone | engenharia-reversa, roteiro-e-copy (molde), voz-dirigida, motion-2d ou 3d-fotorrealista, edicao, som, critica-e-qualidade, variacoes-em-lote, entrega |
| Lote de roteiros (10, 30, 100) | roteiro-e-copy (moldes x eixos), engenharia-reversa se houver referências, voz-dirigida (lote), variacoes-em-lote, critica-e-qualidade (por amostra), entrega |
| Reels orgânico, UGC, depoimento, explicativo | roteiro-e-copy, voz-dirigida, edicao, motion-2d, som, critica-e-qualidade, entrega |
| Filme de lançamento, cara de foto de produto | roteiro-e-copy, identidade-visual, 3d-fotorrealista, edicao, som, critica-e-qualidade, entrega |
| Tipografia cinética | roteiro-e-copy, voz-dirigida, motion-2d, edicao, som, critica-e-qualidade |
| Só a voz | voz-dirigida |
| Só música, efeitos ou mix | som, depois critica-e-qualidade |
| Revisar um filme pronto | critica-e-qualidade |
| Kit de marca, tokens, componentes | identidade-visual |
| Mais versões de um filme aprovado | variacoes-em-lote, critica-e-qualidade (amostra), entrega |
| Formatos, zonas seguras, checagem final | entrega |

## Como funciona

Cada etapa grava um arquivo que a próxima lê, então qualquer etapa se refaz sozinha. Em cada STOP o agente mostra o material e espera o seu ok.

```mermaid
flowchart LR
    A[Briefing] --> B[Roteiro]
    B --> S1{{"STOP 1: roteiro aprovado"}}
    S1 --> C[Voz]
    C --> S2{{"STOP 2: amostra de tom aprovada"}}
    S2 --> D[Imagem: 2D ou 3D]
    D --> S3{{"STOP 3: quadros de estilo aprovados"}}
    S3 --> E[Edição]
    E --> F[Som]
    F --> G[Crítica]
    G --> S4{{"STOP 4: prévia aprovada"}}
    S4 --> H[Entrega 60 fps]
```

## Portões de qualidade

| Área | Limiar |
|---|---|
| Voz | 4,6 a 5,2 sílabas/s; faixa de 13 a 16 semitons (p5 a p95); nota mínima 85, fidelidade ≥ 0,95, pronúncia OK |
| Som | −14 LUFS integrado, pico real ≤ −1 dBTP; efeitos no máximo 12 dB abaixo da voz |
| Edição | toda cena e palavra na tela presas à palavra falada; nenhum trecho parado acima de 0,5 s |
| Tela 9:16 | 1080×1920; nada importante nos 380 px de baixo nem na faixa de cima; margem lateral ≥ 60 px |
| Crítica | dois críticos independentes; nada vai ao ar abaixo de 8 em qualquer critério; uma rodada de correção por versão |
| Cópia | nenhuma sequência de 4 ou mais palavras igual à referência |

Cada skill lista seus portões, com o comando que mede cada um.

## Caminho gratuito e caminho pago

- **Gratuito:** modelos abertos, voz local, Chromium e FFmpeg, sem assinatura: [docs/03](docs/03-trilha-gratuita.md).
- **Pago:** vozes de locutor e música produzida, opcionais: [docs/04](docs/04-trilha-paga.md).

## Docs

O manual completo está em [docs/README.md](docs/README.md).

## Contribuindo

Issues e pull requests são bem-vindos. Leia o [CONTRIBUTING.md](CONTRIBUTING.md) e o [Código de Conduta](CODE_OF_CONDUCT.md). Para relatar uma vulnerabilidade, veja o [SECURITY.md](SECURITY.md).

## Licença

Código sob [MIT](LICENSE); documentação sob [LICENSE-docs.md](LICENSE-docs.md).

## Como citar

Veja o [CITATION.cff](CITATION.cff), ou:

```bibtex
@software{molinari_adwright_2026,
  author  = {Molinari, Filipe},
  title   = {Adwright},
  year    = {2026},
  version = {5.0.0},
  url     = {https://github.com/FilipeMolinariMoura/adwright}
}
```
