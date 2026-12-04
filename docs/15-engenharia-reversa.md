# 15. Engenharia reversa de anúncios

[← 14. Estudo de caso](14-estudo-de-caso-a-bancada.md) · [Índice](README.md) · Próximo: [16. Stack ampliada →](16-stack-ampliada.md)

O melhor anúncio do seu nicho já é uma especificação pronta. Ele passou pelo teste mais caro que existe, o dinheiro de quem anuncia. Este capítulo transforma um vídeo de referência em números, depois em um molde de roteiro e numa biblioteca de cenas, e por fim num clone fiel com a sua marca. Só depois disso vêm as variações e as versões melhores que a referência.

A regra de ouro: **copie a linguagem, nunca a marca.** Ritmo, estrutura retórica, tipografia cinética, viradas de cor e movimento de câmera são linguagem de gênero. Nome, mascote, slogan, filmagens, música e o texto literal são de quem fez.

```
Referência → Ficha medida → Decupagem → Sistema → Régua de voz → Molde de roteiro → Clone fiel → Conferência → Variações → Melhor que a referência
     1             2            3           4            5               6               7             8            9               10
```

## 15.1 Junte a referência

- Serve gravação de tela do celular (Reels, Stories, TikTok). A interface da rede (botões, barra, ícones) é ignorada na leitura, mas fica no quadro: anote o recorte útil.
- O começo de uma gravação costuma mostrar o fim do vídeo anterior. Descarte esses quadros e não descreva pessoas que não fazem parte do anúncio.
- Guarde as referências numa pasta do projeto do cliente, fora do repositório público.

## 15.2 Ficha medida (automática)

```bash
uv run scripts/engenharia_reversa.py ref01.mp4 ref02.mp4 --saida criativos/<cliente>/engenharia-reversa
```

Para cada vídeo, o script grava a folha de contato com o tempo em cada quadro, um quadro depois de cada troca de imagem (`scdet` do ffmpeg), a fala com o tempo de cada palavra, a separação de voz e trilha (se o `demucs` estiver instalado) e um `relatorio.md` com:

| Medida | Para que serve |
|---|---|
| Trocas de imagem e plano médio | o ritmo de montagem a igualar |
| Primeira palavra | se o anúncio abre falando (quase sempre: 0 a 50 ms) |
| Palavras por minuto, com e sem pausas | a velocidade da voz a pedir ao motor de voz |
| Pausas entre frases | o que a voz sintética precisa respeitar |
| Paleta dominante | as cores de cada "mundo" do filme |

A ficha diz **quanto**. Ela não diz **por quê**. O porquê sai da decupagem.

## 15.3 Decupagem plano a plano

Abra os quadros a 10 fps no filme inteiro e a 30 fps em volta de cada transição. Quadro parado esconde o movimento: a curva de aceleração mora nos quadros do meio.

Para cada plano, registre: início e fim, fala, texto na tela, fundo e cor, elementos, movimento de entrada e de saída, transição e efeito sonoro. Depois, nomeie o **vocabulário de movimento** com parâmetros que dê para programar:

| Nome | Exemplo de parâmetros medidos num anúncio de tipografia cinética |
|---|---|
| palavra-soco | entra a 110% desfocada, assenta em 120 ms; brilho de 100% para 50% em 350 ms |
| palavra gigante com recuo | corte seco a 133%, recua para 100% em 480 ms, quase linear |
| flash negativo | 2 a 3 quadros invertidos só na virada de "mundo" de cor |
| card que chega pela câmera | entra a 135% da largura, assenta em 200 ms e segue encolhendo 5% por segundo |
| sincronia | palavra comum entre −50 e +150 ms do início audível; palavra-soco antecipa 100 a 300 ms |

Separe o que é 3D de verdade do que é 2D com brilho e sombra. Em geral, o 3D só aparece no objeto que ilustra a palavra, e o resto é tipografia.

## 15.4 O sistema

Quando duas ou mais referências vêm do mesmo estúdio ou do mesmo gênero, junte as decupagens num **sistema**, escrito como especificação:

1. Paleta por "mundo" (escuro de marca, vermelho de dor, branco de virada), já traduzida para a marca do cliente.
2. Tipografia: família, peso, itálico, tamanhos em fração da largura do quadro (apoio 0,09 W, lista 0,16 W, soco 0,28 W).
3. Grade do quadro 9:16 e zonas seguras.
4. Regras de ritmo com números (plano novo a cada 1,7 a 2,1 s; evento de texto a cada 0,35 a 0,8 s; 4 a 6 viradas de cor).
5. Estrutura retórica, bloco a bloco, e por que funciona.
6. Biblioteca de cenas com nome, parâmetros e motor (2D em `lib/cena.js`, 3D em `lib/3d`).
7. O que é marca deles e o que é linguagem de gênero.

O sistema é o ativo mais valioso do trabalho: um sistema bem escrito produz dezenas de anúncios.

## 15.5 Régua de voz

A voz da referência vira uma régua objetiva para a voz sintética. Separe a voz da trilha, extraia o contorno de tom (F0) e meça:

- palavras por minuto e sílabas por segundo;
- faixa de tom em semitons;
- como cada afirmação termina (em locutores de anúncio, de 3 a 6 semitons abaixo do meio da frase, nunca subindo);
- como termina a pergunta de "o que, quem, como" (desce, ao contrário da pergunta de sim ou não);
- pausas entre frases, nas vírgulas e entre os itens de uma lista em staccato;
- onde cai a ênfase.

O `scripts/voz_avaliar.py` aplica parte dessa régua às tomadas. Os detalhes de direção estão no [capítulo 12](12-voz-dirigida.md).

## 15.6 Molde de roteiro e matriz de variações

O molde é a estrutura da referência com o tempo de cada bloco, sem o texto dela. Exemplo de molde de 20 s, no gênero "o concorrente fez diferente":

| Bloco | Tempo | Função |
|---|---|---|
| Paradoxo | 0 a 3,5 s | esforço sem resultado que o dono sente na planilha |
| Inimigo | 3,5 a 8 s | o concorrente está ganhando; tira a culpa do espectador e cria urgência |
| Pergunta-ponte | 8 a 9 s | abre a lacuna de curiosidade; marca a virada para o branco |
| Mecanismo | 9 a 13 s | concreto e específico, nunca genérico |
| Staccato | 13 a 19 s | verbos de trabalho, cada um com prova visual |
| Fecho | 19 a 20 s | uma palavra que retoma o gancho |

Escreva vários roteiros por molde variando um eixo por vez: a dor, o nicho, o mecanismo, a cena do gancho. O primeiro de cada molde é um **clone quase literal**, para calibrar a produção contra a referência.

## 15.7 Clone fiel e conferência

1. Construa o clone com a narração-guia (pode ser uma voz provisória; o filme se reajusta quando a voz final chegar, porque tudo é preso às palavras).
2. Gere o comparativo lado a lado na mesma altura (`ffmpeg ... hstack`) e uma folha de quadros pareados por plano.
3. Meça com a skill **reanimate** (quadros, `compare.ts`, `easing.ts`): erro de tempo por evento, curva de aceleração de cada elemento-chave e diferença média. A régua é a do capítulo 8: julgue no movimento.
4. **Portão:** ritmo, escala do texto, brilho e viradas batem com a referência. O comparativo é aprovado antes de qualquer variação.

## 15.8 Melhor que a referência

Só depois do clone aprovado. O que costuma dar para superar:

- **Prova real no lugar de ilustração:** a interface verdadeira do produto onde a referência usa um card genérico.
- **Acabamento:** 60 fps, desfoque de movimento real, 3D com profundidade de campo onde a referência usa 2,5D.
- **Som:** efeitos presos a cada evento visual, cama que some antes das viradas, mix a −14 LUFS.
- **Voz:** entonação medida contra a régua e aprovada de ouvido.
- **Fecho:** CTA com a marca e o próximo passo, que muitas referências cortam.

## 15.9 Conformidade

- Nada de marca de terceiros como se fosse do cliente. Logos de canais (por exemplo, o de um app de mensagens) podem ser usados para indicar integração, seguindo as regras de marca do dono do logo; a plataforma de anúncios pode reprovar, então tenha uma versão com um ícone genérico.
- Nada de depoimento, número de clientes ou resultado inventado.
- Narração sintética segue as políticas da plataforma de anúncios.

> **Conferência de copy, antes da voz.** `python3 scripts/conferir_copia.py <roteiros.json> refs/*.json` lista cada fala com 4 ou mais palavras seguidas iguais a uma referência. Estrutura genérica pode ficar; gancho, bordão e frase de efeito da referência não. Em 03/12, duas varreduras manuais deixaram passar 12 frases copiadas: só a conferência automática pegou tudo. Texto trocado depois da voz custa voz nova e remontagem do filme.
