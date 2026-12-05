# Legenda queimada e palavra-soco

Legenda existe para quem assiste sem som. A história precisa se entender no mudo.

## Legenda
- Entra na palavra falada (início audível), sai antes da próxima ideia. Chegada no máximo 1 quadro antes do início audível.
- De 2 a 4 palavras por vez; no máximo 5 palavras na tela; uma palavra de acento.
- Na tela vai a palavra-chave, não a frase inteira da fala.
- Caixa mista, peso 500 a 600. No máximo duas famílias (uma grotesca, uma serifada itálica no acento). Caixa alta pesada em três linhas é o sinal de modelo pronto.
- Altura de maiúscula de 3,8% a 4,8% do quadro. Texto a ler tem ao menos 30 px de altura de letra no quadro final.
- Contraste de pelo menos 4,5:1 no pior 5% da caixa, medido no quadro renderizado (3D: `node lib/3d/render.mjs --film <film> --contrast`).
- Uma linha de base fixa para todas as legendas; o assunto desce, a legenda não sobe. Fora das zonas de interface da rede.
- Se uma tela passa por trás da legenda, use véu ou troque a tinta; meça de novo.

## Palavra-soco
A palavra que carrega a ideia. Ela tem tratamento próprio:
- Entra maior e desfocada (por exemplo a 110%), assenta em cerca de 120 ms, com brilho que cai em cerca de 350 ms.
- Variante gigante: corte seco a 133%, recua a 100% em cerca de 480 ms, quase linear.
- Cai no início audível da sílaba tônica, medido (`scripts/inicios.py`; valores conferidos à mão ficam em `assets/inicios-conferidos.json`).
- Nunca antes do início audível por mais de 1 quadro (gate da skill). Referências costumam antecipar a palavra-soco; no nosso padrão ela cai no som.
- Um soco por frase, no máximo. Acompanhado de som no mesmo instante (`som`), nunca sobre a sílaba tônica da fala.

## No motor 2D
`headline()` com `W_('Sua semana virou | uma *pilha?*')`: `|` quebra a linha, `*palavra*` recebe o acento. Cada palavra entra com desfoque de 12 px a 0, subindo 20 px, com 60 ms entre palavras. Variação `window.ESTILO = 'impacto'` põe itálico pesado em caixa alta nos títulos de display.
