# Pesquisa de referências sem baixar vídeo

Extrato de `docs/09-pesquisa-de-referencias.md`. Serve para destilar regras com número de um gênero quando não há arquivo de vídeo.

## O que dá para ler

| Fonte | Dá para ler | Precisão |
|---|---|---|
| Miniaturas de pré-visualização (320x180, uma por segundo nos curtos) | ritmo, enquadramento, paleta, tipografia | contagem com erro de +-1 s por plano; lente e luz são estimativa |
| Metadados públicos (título, duração, capítulos) | contexto | boa |
| Biblioteca de anúncios (dias no ar) | sinal indireto de longevidade | não informa gasto, alcance nem resultado |
| Som | nada | as miniaturas são mudas |

## Honestidade da coleta (escreva no topo do documento)

1. Não vi os filmes em resolução cheia nem em movimento.
2. Toda medida de lente, abertura e pixels é leitura visual sobre miniaturas.
3. Não ouvi nenhum filme; o que se diz de som é convenção do gênero.
4. Não sei quem produziu os filmes e não atribuo autoria.

## Saídas

Tabela de referências (10 a 20 filmes, com o motivo de cada um), regras com número de partida e análise de lacunas (o seu material medido contra as regras). Modelo: `templates/referencias.md`.

## Regras de partida do "visual caro" (1080x1920)

| # | Regra | Números de partida |
|---|---|---|
| 1 | Encha o quadro | objeto em 55 a 75% da largura; >= 60% da área trabalhada |
| 2 | Lente longa | herói em 85 a 100 mm; geral no máximo 50 mm |
| 3 | Um plano nítido | foco na palavra dita; troca de foco em 0,4 a 0,6 s |
| 4 | Câmera sempre em movimento, nunca correndo | empurrão de 2 a 6% ou órbita de 3 a 8 graus; no máximo 3 movimentos fortes |
| 5 | Luz com três papéis | principal : preenchimento de 4:1 a 8:1 |
| 6 | Matéria tem defeito | toda aresta com raio; nada totalmente liso |
| 7 | Tela é luz e é legível | letra com pelo menos 30 px de altura onde precisa ser lida |
| 8 | Tipografia fina | no máximo 2 famílias; no máximo 5 palavras na tela e uma de acento |
| 9 | Uma base, um acento | acento em até 8% da área; percentil 5 de luminância <= 8/255 no escuro |
| 10 | Textura de lente | grão 3 a 5%; vinheta 12 a 18% |
| 11 | Montagem com intenção | 10 a 12 planos em 30 s; corte 2 quadros antes da palavra; zero fusão |
| 12 | Todo evento visual tem som | -14 LUFS e -1 dBTP |

São pontos de partida; o look-dev calibra cada um.
