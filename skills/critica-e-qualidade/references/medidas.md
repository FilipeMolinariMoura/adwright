# Medidas por crítico

Extrato de `docs/08-qualidade-e-solucao-de-problemas.md` §8.5 e §8.6. Toda nota sobre número vem com o número.

## Crítico de imagem

| Medida | Como | Limite |
|---|---|---|
| Preto do mundo escuro | percentil 5 de luminância do quadro | <= 8/255 |
| Brancos do mundo claro | pico de luminância | perto de 225; acima de 235 estoura |
| Cor do fundo claro | média RGB de uma área lisa | osso quente, não cinza neutro |
| Contraste das legendas | razão WCAG no pior 5% da caixa, no quadro renderizado | >= 4,5:1 |
| Ocupação do quadro | fração de pixels com conteúdo | >= 60% |
| Posição de legenda e assunto | coordenadas em pixels | assunto fora da faixa da legenda |
| Contato com o chão | distância objeto-sombra em pixels | 0 (fresta clara faz flutuar) |

Comando 3D: `node lib/3d/render.mjs --film <film> --contrast`.

## Crítico de montagem e som

| Medida | Como | Limite |
|---|---|---|
| Primeira ação | diferença entre quadros nos primeiros segundos | <= 0,5 s |
| Parado | `freezedetect=n=-60dB:d=0.5` | nenhum trecho de 0,5 s |
| Flash branco | YAVG > 235 por quadro (`signalstats`) | nenhum, salvo o declarado |
| Cortes | `scdet=t=10:s=1` | cada corte 1 a 3 quadros antes da palavra |
| Loudness e pico | `npm run checar -- <f>` | -14 LUFS (+-1), <= -1 dBTP |
| Cama nos vãos | `medir_vaos.py <film> --passa-alta 300` | de 10 a 15 LU abaixo da voz |
| Efeitos contra a voz | `medir_vaos.py <film> --efeitos t1,t2` | no máximo 12 dB abaixo; nenhum na sílaba tônica |
| Nível por frase | `medir_vaos.py` imprime a dispersão | pequena entre frases e vozes |
| Voz | `voz_nota.py` e `voz_avaliar.py` | nota >= 85, fidelidade >= 0,95, pronúncia OK |

## Achados que se repetem (lista de conferência)

| Achado | Ajuste em número | Critério que sobe |
|---|---|---|
| Objeto sem contato com o chão | decalque de sombra de contato, fresta de 0 px | realismo |
| Fundo claro sem temperatura | osso quente, brancos perto de 225 | realismo, consistência |
| Legenda sobre o produto | assunto N px mais abaixo, topo do celular abaixo de y = 560 | composição, tipografia |
| Contraste de legenda baixo | trocar a tinta até >= 4,5:1 | tipografia |
| Plano sem movimento | deriva lenta de câmera em todo plano | ritmo, movimento |
| Começo arrastado | cortar a chegada até a ação em 0,5 s | gancho |
| Música some nos vãos | sidechain suave (`--music-db 2 --duck-threshold 0.08 --duck-ratio 3 --duck-attack 15 --duck-release 350`) | desenho de som |
| Efeito inaudível | subir até no máximo 12 dB abaixo da voz | desenho de som |
| Impacto adiantado | no início audível da palavra, não no `t0` do Whisper | ritmo, som |
