---
name: fabrica
description: Método da Fábrica de Criativos para produzir anúncios e vídeos orgânicos em código (tipografia cinética, 2D, 3D fotorrealista, voz com entonação medida) e identidades visuais com componentes. Use quando pedirem criativo, anúncio, reels, stories, vídeo orgânico, roteiro de anúncio, lote de roteiros, narração, "fazer igual a este vídeo", clonar ou fazer engenharia reversa de um anúncio, identidade visual, kit de marca, componentes ou design system para qualquer projeto.
---

# Fábrica de Criativos

Repositório: `~/Projetos/FilipeMolinariMoura/fabrica-de-criativos` (rode tudo de lá). Leia `HANDOFF.md` antes de qualquer produção: ele tem as regras que não se quebram e as armadilhas mais caras. O manual está em `docs/` (capítulos 01 a 17).

## 1. Encaminhe o pedido

| O pedido | Caminho | Leia |
|---|---|---|
| Anúncio ou vídeo novo, sem referência | Método em 10 etapas, com os pontos de PARE | `docs/01-metodo.md`, `HANDOFF.md` §3 |
| "Faz igual a este vídeo", vídeos de referência anexados | Engenharia reversa → sistema → molde → clone fiel → variações → melhor que a referência | `docs/15-engenharia-reversa.md` |
| Lote de roteiros (10, 30, 100) | Moldes × eixos (dor, nicho, mecanismo, gancho), um clone quase literal por molde | `docs/07-roteiro-e-copy.md`, §15.6 |
| Voz, narração, "a entonação está ruim" | Modelo mais novo + texto dirigido + régua + escuta às cegas | `docs/17-entonacao.md`, `docs/12-voz-dirigida.md` |
| Cena 3D, objeto de produto, logo 3D | Motor `lib/3d` (three.js, DOF, desfoque de movimento) | `docs/11-3d-fotorrealista.md` |
| Tipografia cinética, motion 2D | `lib/cena.js` (ou HyperFrames + GSAP para lotes 2D) | `docs/06-tecnicas-de-motion.md`, `docs/16-stack-ampliada.md` |
| Identidade visual, kit de marca, componentes | Frente de identidade (§4 abaixo) | `docs/10-look-dev.md` |
| Trilha, efeitos, mixagem | Cama + efeitos presos aos eventos, −14 LUFS | `docs/13-som.md` |

## 2. Onde fica cada coisa

- **Material de cliente** (briefing, marca, referências, roteiros, voz, telas, filmes) fica em `criativos/<cliente>/`, que está fora do git. Nunca entra no repositório público, nem em docs, nem em exemplos.
- Por cliente: `criativos/<cliente>/briefing.md`, `marca.json` (formato de `lib/marca.json`), `engenharia-reversa-<data>/` (refs, decupagens, sistema, `roteiros.json`) e uma pasta por filme.
- Voz gerada: `voz/<id-do-filme>/`. Entregas: `entrega/previas/` e `entrega/finais/`.
- Chaves só no `.env` da raiz (ElevenLabs, Fish). Nunca no chat, nunca no git.

## 3. Como trabalhar

1. **Comece medindo.** Com referência: `uv run scripts/engenharia_reversa.py <videos> --saida criativos/<cliente>/engenharia-reversa-<data>`. Depois, decupagem lendo os quadros de verdade (10 fps no filme, 30 fps nas transições). Duas referências por agente em paralelo, com saída em arquivos `decupagem-refNN.md` e um `sistema-<estilo>.md`.
2. **Roteiro antes da voz, voz antes do filme.** `roteiros.json` no formato de `templates/roteiro.json`, com `molde`, `cenas` (nomes da biblioteca do sistema) e `afirmacoes` (de onde vem cada promessa). PARE para aprovar o roteiro.
3. **Voz:** `scripts/voz_dirigida.py amostras ... --presets v4-dirigida,v4-solta` (Eleven v4 com marcações), `scripts/voz_regua.py` contra a régua da referência, `scripts/voz_avaliar.py`, e escuta às cegas com a referência como âncora. PARE: a pessoa aprova de ouvido. Nunca acelerar, encurtar pausa ou emendar tomada. Para montar o filme antes da voz final, use uma voz-guia (Fish ou Kokoro): o filme se reajusta sozinho, porque tudo é preso às palavras.
4. **Filme:** `node fabrica.mjs novo <id> "Título" criativos/<cliente>/<id>`, tudo preso às palavras com `wt()`, função pura do tempo. Primeiro o clone fiel com comparativo lado a lado (`ffmpeg hstack`) e conferência quadro a quadro com a skill **reanimate**; só depois as variações.
5. **Crítica independente:** dois agentes novos, sem a conversa da construção (imagem; montagem e som), com a rubrica de `docs/08`. Nada sai abaixo de 8.
6. **Prévia antes do final, sempre.** `npm run previa -- <filme>` → mande o vídeo assim que existir → `npm run final -- <filme>` → `npm run checar -- entrega/finais/<arq>.mp4`.

**Máquina dividida:** um render pesado por vez, com a trava `/tmp/mac-pesado.lock` e `nice -n 10`. Agentes em paralelo só testam com poucas amostras.

## 4. Frente de identidade visual e componentes

Uma marca bem definida alimenta todos os filmes, as landings e os apps do mesmo projeto.

1. **Briefing de marca:** público, tom, concorrentes, o que a marca não pode parecer.
2. **Referências medidas** (capítulo 9 e 15): paleta, tipografia, grade e movimento dos 5 a 10 melhores do segmento.
3. **Direção:** skill **hallmark** (piso contra o visual "gerado", uma ideia por tela) e **canvas-design** para pranchas estáticas. Três direções, uma aprovada (PARE).
4. **Tokens:** `marca.json` no formato de `lib/marca.json` (cores, fontes, logotipo em SVG, cartão final). É o mesmo arquivo que os filmes leem.
5. **Componentes:** botões, cards, chat, telas de produto, em HTML/React, com o acabamento de movimento da skill **emil-design-eng** (e **choreograph** para entradas em grupo). Os mesmos componentes viram as telas dos filmes: nunca invente interface que o produto não tem.
6. **Logo e objetos 3D:** `lib/3d` e as skills **threejs-***.

## 5. Ferramentas e skills instaladas

| Para | Use |
|---|---|
| Medir uma referência | `scripts/engenharia_reversa.py`, ffmpeg `scdet` |
| Clonar e conferir movimento quadro a quadro | skill `reanimate` (precisa do Bun) |
| Separar voz e trilha | `demucs --two-stems vocals <audio>` (já usado pelo `engenharia_reversa.py`) |
| Transcrever com o tempo de cada palavra | `mlx_whisper` (padrão) ou `whisper-cli` (mais rápido) |
| Recortar pessoa ou objeto | `rembg` (extra `cpu`), MediaPipe num ambiente uv com Python 3.12 |
| Cortar silêncio e tempo morto de gravação | `auto-editor` |
| Motion 2D em lote | HyperFrames (+ skills `hyperframes`, `gsap-*`) como segundo motor |
| 3D | `lib/3d` + skills `threejs-*` |
| Voz | ElevenLabs v4 (`voz_dirigida.py`), Fish (`voz_fish.mjs`), Kokoro (grátis) |

Detalhes, licenças e quando NÃO usar cada uma: `docs/16-stack-ampliada.md`.
