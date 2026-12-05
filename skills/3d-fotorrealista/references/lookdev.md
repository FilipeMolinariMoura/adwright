# Look-dev: aprovar a aparência antes de construir

## O que entregar
| Entrega | Quantidade | Para quê |
|---|---|---|
| Quadros de estilo | 3 ou 4, qualidade final | Um por mundo de luz, o plano mais difícil, o cartão final |
| Teste de movimento | 1, de 4 s | Quadro parado perdoa o que o movimento denuncia |
| Avaliação de realismo | 1 por quadro, de 1 a 10 | Régua fixa |
| Lista de refinamentos | 1 | Plano das próximas rodadas |
| Tempos de render | 1 tabela | Custo do filme inteiro |

Ficha em branco: `templates/quadros-de-estilo.md`.

## O que mais pesa para parecer fotografia (em ordem)
1. Profundidade de campo por acumulação, não por pós-processamento.
2. Pretos de verdade (percentil 5 de luminância no escuro de no máximo 8/255).
3. Especular só do ambiente em tudo que é liso.
4. Um softbox por plano, posicionado por cálculo (direção que o vidro da tela espelha para a câmera).
5. Digitais: mapa de rugosidade sobre o vidro, visível só onde há reflexo.
6. Chão com reflexo renderizado (câmera espelhada por amostra): endurece perto do contato, amolece longe.
7. Vidro com aresta própria (face quase incolor, aresta com absorção forte).
8. Bloom só de emissivos.
9. Lente longa e diafragma fechado o bastante: 85 mm nos planos de produto, 100 mm no macro, f/4 para manter texto legível.
10. Acabamento contido: grão de 3% a 5%, vinheta de 12% a 18%, aberração mínima nos cantos, saturação cerca de 8% abaixo.
11. Cada material com a sua dose do estúdio (chão sem luz ambiente, vidro de tela pouco, metal metade no mundo claro).

## As 12 regras do visual caro (números de partida)
Encher o quadro (55% a 75% da largura) · lente longa (85 a 100 mm; macro 100 a 135 mm; geral no máximo 50 mm) · um plano nítido só (f/1,8 a f/2,8 macro; f/4 geral) · câmera que nunca para (empurrão 2% a 6% ou órbita 3° a 8°) · luz com três papéis (principal suave, contraluz 1 a 2 stops acima, preenchimento negativo; HDRI só reflexo 0,3 a 0,6) · matéria com defeito (toda aresta com raio; rugosidade do alumínio 0,30 a 0,45) · tela é luz e é legível (inclinada de 8° a 25°) · tipografia fina (duas famílias, caixa mista) · uma base e um acento (acento em até 8% da área) · textura de lente · montagem com intenção · todo evento visual tem som. Detalhe: `docs/09-pesquisa-de-referencias.md`, seção 9.3.

## Diagnóstico rápido
| Sintoma | Ajuste |
|---|---|
| Fundo leitoso, bokeh demais, chão cinza | Estúdio mais escuro, poucos pontos de luz, sem especular direto no chão |
| Reflexo na tela imprevisível | Ambiente por plano com softbox calculado |
| Sem direção de arte | Dois mundos, duas famílias de fonte, bloom só de emissivos, vidro em camadas, herói perto de 58% da largura |
| Vidro com cara de acrílico | Aresta própria, f/4 no herói, macro oblíquo com luz âmbar |
| Sombras fracas no mundo claro | Câmera mais alta, luz em três quartos de trás |
| Névoa branca no notebook | Mapa de digitais mais suave, sem especular direto nas teclas |
| Clarão branco na tela | Softbox do HDRI refletido: passe `envMap` por material |
| Pronto para aprovar | Finais a 768 spp, pretos medidos, teste de movimento |

## Custo de um quadro (máquina de exemplo, M1 Pro, 1080x1920)
Prévia 16 spp: 0,06 a 0,5 s · movimento 192 spp: 0,5 a 4,5 s · foto 768 spp: 2 a 18 s. Plano com vidro maciço custa cerca de 8 vezes mais (cada camada de vidro é mais uma passada). Pouco vidro com transmissão, só onde conta a história.

## Medir
Percentil 5 e pico de luminância de um quadro (qualquer imagem):
```bash
uv run --quiet --with pillow --with numpy python -I -c "
import sys, numpy as np
from PIL import Image
a = np.asarray(Image.open(sys.argv[1]).convert('L'), dtype=float)
print('p5=%.1f/255  p99=%.1f/255' % (np.percentile(a, 5), np.percentile(a, 99)))
" out/<film>/stills/<frame>.png
```

## Checklist da etapa
- [ ] Um quadro por mundo de luz, mais o cartão final
- [ ] Teste de movimento de 4 s
- [ ] Régua escrita antes da avaliação
- [ ] Avaliação e lista de refinamentos por quadro
- [ ] Segunda avaliação independente
- [ ] Pretos medidos
- [ ] Tabela de tempo de render
- [ ] Aprovação de quem pediu
