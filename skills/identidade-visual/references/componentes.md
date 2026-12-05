# Componentes reutilizáveis nos filmes

Um componente é especificado uma vez (propriedades, estados, movimento) e existe em duas formas: HTML/CSS ou React para a web, e a primitiva de `lib/cena.js` que o desenha no filme. A tela de produto mostrada no filme vem de captura real ou do mesmo componente renderizado; nunca de uma interface inventada.

## Contrato de cada componente
| Campo | Conteúdo |
|---|---|
| Nome e papel | O que é e onde aparece |
| Propriedades | Texto, ícone, tom (`destaque` ou neutro), tamanho |
| Estados | Repouso, aceso, pressionado, desativado |
| Movimento | Mola (`SPRING.snappy` para interface, `SPRING.gentle` para câmera), duração, atraso entre itens |
| Tokens usados | Só chaves de `tokens.json`; nenhum hex solto |
| Forma no filme | A primitiva de `lib/cena.js` |
| Forma na web | Arquivo e classe CSS |

## Mapa para as primitivas existentes
| Componente | Primitiva no filme |
|---|---|
| Botão em pílula (aceso, pressionado, varredura) | `pill` |
| Etiqueta | `chip` |
| Cartão | `card`, `appCard` |
| Vidro | `vidro` |
| Moldura de aparelho | `phone`, `statusBar` |
| Barra e abas de aplicativo | `chrome` |
| Campo de texto com cursor | `fieldText`, `focusRing` |
| Avatar, QR, scanner | `avatar`, `qrCode`, `scanner` |
| Ícones | `I.*` |
| Cursor e toque | `cursor`, `tap`, `ripple` |
| Título animado | `headline` com `W_` |
| Logo (sem arquivo) | `logoMarca` |
| Logo (arquivo ou sequência) | `IMG.logo` em `endCard`, `logoSeq` |
| Cartão final | `endCard`, textos em `fim` do `tokens.json` |
| Fundo | `bgLight`, `bgDark`, `bgCampos` |
| Transições | `blurZoom`, `lightSweep`, `bloomRing` |

## Regras
- Cada componente só usa cores de `C` (derivadas de `MARCA.cores`); mudar a marca muda todos juntos.
- Animação com mola calculada pelo tempo; entrada em grupo com defasagem curta (de 60 a 110 ms por item).
- Estados acesos nos instantes da fala (`wt()`), não o tempo todo.
- Texto a ler com pelo menos 30 px de altura de letra no quadro final do filme.
- Para um tema escuro, `window.TEMA = 'escuro'` troca fundo e tinta sem reescrever o filme.

## Para filme 3D
O logo entra do vetor SVG (uma peça por caminho, cor exata). As cores do tokens alimentam o acento da luz (recorte, acento) e a tipografia das legendas. Sequência de PNG de um logo animado em outro programa: `ae/logo3d` e `logoSeq`.
