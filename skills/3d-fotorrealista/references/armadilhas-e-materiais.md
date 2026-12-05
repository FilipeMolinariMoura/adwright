# Armadilhas conhecidas e materiais

## Armadilhas
| Armadilha | Sintoma | Como evitar |
|---|---|---|
| `scene.environment` ignora `material.envMapIntensity` | Clarão de softbox na tela; sombras lavadas no chão claro | Atribuir o mapa em `material.envMap`, com a dose de cada material (`studio.applyEnv`) |
| Luz que se move imprime pontos em superfície polida | N pontinhos brilhantes em vidro ou cromado | Brilho só do ambiente (`envSpecOnly`); no metal acetinado atenue por mundo (`flaggedSpec`) |
| Bloom por limiar em cena clara | O ciclorama inteiro brilha | Bloom só de emissivos, em passe próprio (`mesh.layers.enable(1)`) |
| Vidro atrás de vidro some | A segunda placa desaparece | `glassLayers`, de trás para a frente |
| Poucas amostras no desfoque | Padrão de pontos em texto desfocado | 128 spp de piso; 192 a 256 em movimento; 768 parado |
| Vidro falso | Blocos de cor com borda acesa | Transmissão e atenuação de verdade e algo com textura atrás do vidro |
| Objetos flutuando no mundo claro | Fresta clara de 12 a 18 px entre objeto e sombra | Decalque de sombra de contato por objeto |
| Fundo "claro" que é cinza | Vazio técnico | Osso quente, foco de luz que deixa os cantos cair cerca de um stop e meio |
| Legenda sobre o assunto | Texto em cima do celular | Linha de base fixa para legendas; o assunto desce |
| Quadro frontal | Régua de pinos parece gráfico de barras | Girar objeto e câmera; luz rasante |
| Movimento que chega antes da hora | Transformação 87% pronta 250 ms antes do impacto | Segurar e resolver em 2 quadros no início audível |
| Canvas de tela grande por amostra | Render dezenas de vezes mais lento | Redesenhar uma vez por quadro em `prepare` |
| Logo traçado de PNG | Letras moles, cores fora | Do vetor SVG, uma peça por caminho, cor exata |
| Furos de letra errados no SVG | Miolo do P ou O preenchido | Contar quantos contornos envolvem cada contorno: ímpar é furo, do menor contorno que o contém |
| Comando relativo depois de fechar o caminho | Peça do logo deslocada | Converter o SVG para coordenadas absolutas antes |
| Chanfro que estoura | Pontas e triângulos saindo | Limpar pontos repetidos, colineares e idas e voltas antes de extrudar |
| Cronômetro que mente | Tempo de render bom demais | Ler um pixel no fim do quadro antes de parar o cronômetro |
| Sombras lavadas no mundo claro | Chão recebendo ambiente sem sombra | Ambiente do chão em zero; o chão reflete pelo passe de espelho |
| Preto leitoso | Fundo emitindo cinza | Fundo com emissão quase nula; confira o percentil 5 |
| Render trava ou estoura o tempo | Vários renders disputando a placa | Um por vez; testes em paralelo com 16 spp ou menos |

## Luz de estúdio (quatro luzes e um ambiente)
| Luz | Papel | Mundo escuro | Mundo claro |
|---|---|---|---|
| Principal | Forma | Suave e moderada, três quartos de frente | Mais forte e fechada, três quartos de trás, foco de luz no chão |
| Recorte | Separa do fundo | Cor fria, mais de 1 stop acima da principal | Fraca |
| Acento | Cor da marca | Rasante | Desligada |
| Céu | Preenchimento com sombra | Baixa | Preenchimento principal |
| Ambiente (HDRI) | Só reflexo | Perto de 0,5, chão escurecido | Perto de 0,42 |

Uma só gradação de cor atravessa os mundos: sombras puxadas para o frio, altas para o quente.

## Materiais (físicos, `MeshPhysicalMaterial`)
| Material | Receita | Detalhe que convence |
|---|---|---|
| Alumínio anodizado | Rugosidade média com mapa de grão | Faixa de luz na aresta chanfrada |
| Vidro de tela | Verniz com rugosidade muito baixa e mapa de digitais | Digitais só onde há reflexo |
| Vidro maciço | Transmissão total, espessura, índice 1,49, cor de atenuação; aresta com material próprio | Aresta mais escura e colorida que a face |
| Papel | Rugosidade alta, fibra no mapa de normais, leve curvatura | Sombra suave entre páginas |
| Chão escuro | Madeira escura (textura CC0) com reflexo por câmera espelhada | Reflexo que se desfaz com a distância |
| Chão claro | Ciclorama osso com fibra de papel e foco de luz | Sombra de contato de cada objeto |

## Refinamentos para ir além
Luz rebatida e cáusticas só nos planos de vidro; aresta de vidro polida por Fresnel; oclusão de ambiente só no termo ambiente; ciclorama com textura; aparelhos com desgaste; digitais de uso (toques e arrastos); bokeh com olho de gato nas bordas.
