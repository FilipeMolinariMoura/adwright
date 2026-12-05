# Decupagem e sistema

Extrato de `docs/15-engenharia-reversa.md` §15.3 a §15.5.

## Campos por plano

Início e fim · fala · texto na tela · fundo e cor · elementos · movimento de entrada e de saída · transição · efeito sonoro.

## Vocabulário de movimento (com parâmetros que dá para programar)

| Nome | Exemplo de parâmetros medidos |
|---|---|
| palavra-soco | entra a 110% desfocada, assenta em 120 ms; brilho de 100% para 50% em 350 ms |
| palavra gigante com recuo | corte seco a 133%, recua para 100% em 480 ms, quase linear |
| flash negativo | 2 a 3 quadros invertidos só na virada de "mundo" de cor |
| card que chega pela câmera | entra a 135% da largura, assenta em 200 ms e segue encolhendo 5% por segundo |
| sincronia | palavra comum entre -50 e +150 ms do início audível; palavra-soco antecipa 100 a 300 ms |

Meça os parâmetros de cada filme; os acima são exemplos de um gênero (tipografia cinética).

## O sistema (especificação)

1. Paleta por "mundo" (escuro de marca, vermelho de dor, branco de virada), já traduzida para a marca do cliente.
2. Tipografia: família, peso, itálico, tamanhos em fração da largura (por exemplo apoio 0,09 W, lista 0,16 W, soco 0,28 W).
3. Grade 9:16 e zonas seguras.
4. Ritmo com números (por exemplo plano novo a cada 1,7 a 2,1 s; evento de texto a cada 0,35 a 0,8 s; 4 a 6 viradas de cor).
5. Estrutura retórica, bloco a bloco, e por que funciona.
6. Biblioteca de cenas com nome, parâmetros e motor (2D em `lib/cena.js`, 3D em `lib/3d`).
7. O que é marca deles e o que é linguagem de gênero.

Um sistema bem escrito produz dezenas de anúncios.

## Régua de voz da referência

Separe a voz da trilha (`demucs --two-stems vocals`, já usado por `engenharia_reversa.py`), extraia F0 e meça: sílabas por segundo, faixa de tom em semitons, como cada afirmação termina, como termina a pergunta "o que/quem/como" (desce), pausas entre frases, nas vírgulas e entre itens de lista, e onde cai a ênfase. Números de passagem: [voz-dirigida](../../voz-dirigida/SKILL.md).

## Conferência do clone

1. Comparativo lado a lado na mesma altura (`ffmpeg ... hstack`) e folha de quadros pareados por plano.
2. Erro de tempo por evento, curva de aceleração dos elementos-chave e diferença média, com a skill `reanimate`.
3. Portão: ritmo, escala do texto, brilho e viradas batem. Julgue no movimento.
