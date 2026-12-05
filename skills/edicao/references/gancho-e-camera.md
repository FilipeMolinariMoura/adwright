# Gancho dos primeiros 1,5 s e câmera sempre viva

## Gancho
Orçamento de tempo:
| Instante | O que precisa ter acontecido |
|---|---|
| Quadro 0 | Imagem pronta com produto, prova ou tensão visível e texto legível |
| 0,0 a 0,05 s | Primeira palavra da voz (anúncios de referência abrem falando) |
| até 0,5 s | Primeira ação visível |
| até 1,5 s | A ideia está clara sem som |
| até 1,8 s | Primeira troca forte de imagem |

Famílias de gancho (detalhe em `roteiro-e-copy`): pergunta de dor, número concreto, contraste antes e depois, afirmação contraintuitiva, "isto que você vê é diferente do que parece", desafio ao espectador, sequência de verbos.

Erros: fade de preto, logo primeiro, "chegada" lenta (corte os segundos de preparo até a ação aparecer em 0,5 s), texto pequeno, gancho que só funciona com som.

Teste: renderize só o começo (`node fabrica.mjs previa <film> --de 0 --ate 4`) e rode G3 e G5. Veja os 4 primeiros segundos sem som.

## Câmera sempre viva
- Todo plano tem movimento contínuo de velocidade constante: empurrão de 2% a 6% ou órbita de 3° a 8°. Ele nunca para e nunca corre.
- No máximo três movimentos fortes no filme; o resto é deriva lenta.
- Movimento forte (giro, queda, tecla) tem antecipação, sobressalto e assentamento: o objeto passa um pouco do destino e assenta.
- No 2D, a "câmera" é escala e deslocamento da cena: zoom em espaço logarítmico `s = a * (b / a) ** p`; fundos com campos de luz (`bgCampos`) em vez de degradê liso; parallax de 2 ou 3 camadas.
- Curvas com `slow in / slow out`; nunca linear.
- Medida: `freezedetect` com `d=0.5` sem ocorrência (gate G3). Meça a energia de diferença entre quadros em tiras a 15 fps: não pode haver "vale" no meio do filme.
- Um quadro que só fica bonito parado não está pronto.
