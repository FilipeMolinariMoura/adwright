# Receitas de motion (resumo do capítulo 6)

Fundamento, receita e erro comum de cada técnica. Detalhe e princípios em `docs/06-tecnicas-de-motion.md`.

| Técnica | Receita | Erro comum |
|---|---|---|
| Molas | Resposta calculada pelo tempo, não acumulada: `spring`, `springU`, `springKeys`, `SPRING.snappy` (interface), `SPRING.gentle` (câmera) | Easing linear |
| Título com desfoque | Cada palavra entra de 12 px de desfoque a 0, subindo 20 px, 60 ms entre palavras (`headline`) | Desfocar a frase inteira |
| Cards de vidro | Desfoque real do fundo, borda clara de 1 px, sombra longa e difusa (`card`, `vidro`) | Sombra curta e escura |
| Pílulas | Acendem na cor da marca no instante da fala (`pill`) | Todas acesas o tempo todo |
| Cursor e toque | Trajetória em arco com mola, anel no toque, som `tap` na lista de eventos | Clique sem antecipação |
| Celular em perspectiva | Captura real dentro do aparelho, zoom até a área citada (`phone`) | Inventar tela |
| Zoom de câmera | `s = a * (b / a) ** p` | Escala linear |
| Fragmentos de profundidade | Recortes flutuando à frente do celular, parallax de 2 ou 3 camadas | Desfoque exagerado |
| Transições | `blurZoom`, `lightSweep`; a cena nova já aparece no primeiro quadro | Flash branco em todo corte |
| Fundo com campos de luz | `bgCampos`, manchas lentas | Mesmo degradê do começo ao fim |
| Desfoque de movimento | Média de subquadros no render final a 60 fps (`samples` de `M.film`; mais subquadros nos cortes) | Filtro estático |
| Grão | Ruído com semente depois do desfoque (`grain`) | `Math.random` |
| Abertura de marca montada | Peças do vetor voam de profundidades diferentes e pousam em batidas, a última no tempo forte; varredura de luz depois; termina idêntico ao arquivo da marca | Logo girando no vazio |
| Saída por mergulho | Mergulho numa área de mesma luminosidade do plano seguinte, em espaço logarítmico | Escuro para claro |
| Cartão final | Marca animada, CTA em pílula, ícone do canal, frase falada na tela (`endCard`, `logoSeq`) | CTA só na fala |

## Padrão visual de filme de lançamento no 2D
| Armadilha | Como fazer |
|---|---|
| Conteúdo pequeno | Objeto principal em 55% a 75% da largura; corte a interface em vez de mostrá-la inteira e pequena |
| Preto lavado | Percentil 5 de luminância no escuro de no máximo 8/255 |
| Só fusões | De 10 a 12 planos em 30 s; corte na palavra |
| Mesmo fundo o filme todo | Dois mundos de cor, troca na virada |
| Caixa alta pesada | Caixa mista, peso 500 a 600, no máximo 5 palavras, uma de acento |
| Código ilegível | Texto a ler com pelo menos 30 px de altura de letra; o resto fora de foco ou fora do quadro |

## Contrato do render
1. O filme é função pura do tempo: `seek(t)` produz sempre o mesmo quadro.
2. Sem `setTimeout`, `requestAnimationFrame`, `Math.random` nem estado entre quadros.
3. O renderizador pode pedir quadros fora de ordem.
