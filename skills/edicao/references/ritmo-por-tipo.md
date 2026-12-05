# Ritmo por tipo de peça

Números de partida para 1080×1920. Calibre com a referência medida (`scripts/engenharia_reversa.py` dá trocas de imagem, plano médio e pausas). Onde a coluna diz "partida", não há medição própria: use a referência do gênero.

## Regras que valem para todo tipo
- Quadro 0 já é imagem pronta. Nunca fade de preto, nunca logo primeiro.
- Primeira ação visível em até 0,5 s; ideia clara em 1,5 s; primeira troca forte de imagem antes de 1,8 s.
- Algo novo na tela a cada 2 a 4 s (plano, escala, cor ou elemento).
- Corte seco preso à palavra; nenhuma fusão como ritmo.
- Escala alternando entre vizinhos: geral, fechado, detalhe.
- Troca de imagem entre frases ou no início de oração, nunca no meio.

## Tabela

| Tipo | Duração | Planos | Evento novo | Observações |
|---|---|---|---|---|
| Anúncio pago de produto (30 s) | 15 a 30 s | 10 a 12 em 30 s | a cada 2 a 4 s | Gancho 0 a 3 s, problema 3 a 9 s, virada perto de 10 s, produto 11 a 21 s, prova 21 a 25 s, CTA 25 a 30 s (`docs/01`, `docs/07`) |
| Anúncio de tipografia cinética (referência medida) | 15 a 25 s | plano novo a cada 1,7 a 2,1 s | evento de texto a cada 0,35 a 0,8 s | 4 a 6 viradas de cor no filme (`docs/15`, seção 15.4) |
| Filme de produto 3D | 30 a 35 s | cerca de 2 s por plano em média | uma ação por plano | Primeira ação em 0,5 s, dois mundos de luz com a troca na virada (`docs/14`) |
| Orgânico, UGC, explicativo, depoimento, lançamento | partida | partida: igual ao anúncio pago | partida: a cada 2 a 4 s | Sem medida própria. Meça 3 a 5 referências do gênero e escreva a régua no `sistema` da engenharia reversa |

## Como escolher
1. Meça a referência do gênero. Se não houver, use a linha do anúncio pago.
2. Divida o roteiro em blocos com tempo; cada bloco ganha de um a quatro planos.
3. Conte as trocas com `scdet` (gate G6 da skill) e compare com a faixa.
4. Se o filme tem menos de 1 troca a cada 4 s, falta evento; se tem mais de 1 a cada 1,5 s fora do gênero cinético, vira ruído.

## Mundos de cor
Dois mundos (por exemplo escuro e claro) com a troca coincidindo com a virada do roteiro. A mesma base neutra, um acento em no máximo 8% da área.
