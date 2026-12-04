# 17. Entonação: a voz que para o scroll

[← 16. Stack ampliada](16-stack-ampliada.md) · [Índice](README.md)

O [capítulo 12](12-voz-dirigida.md) ensina a dirigir a voz. Este capítulo mede a entonação. Voz sintética com palavras certas e melodia errada derruba o anúncio inteiro: a afirmação que sobe como pergunta, a frase achatada, a pausa que some ou que dura um segundo. Aqui a entonação vira número, com uma régua tirada de anúncios de verdade e um teste A/B barato.

## 17.1 A régua

Meça a voz do anúncio de referência (capítulo 15) depois de separar a voz da trilha. Num locutor masculino brasileiro de anúncio de resposta direta, frases curtas em staccato, a régua medida foi:

| Medida | Faixa que passa |
|---|---|
| Velocidade | 140 a 170 palavras por minuto, ou 4,6 a 5,2 sílabas por segundo |
| Faixa de tom (p5 a p95) | 13 a 16 semitons |
| Desvio do tom | 4,0 a 4,8 semitons |
| Fim de afirmação | 100% terminando embaixo, pelo menos 2 semitons abaixo do meio da frase; nenhuma com forma "sobe" |
| Queda na última palavra | de −4 a −12 semitons; mais que isso soa teatral |
| Pergunta com "o que, quem, como, quanto" | desce, como afirmação |
| Pergunta de sim ou não | é a única que sobe |
| Pausa entre frases | 0,10 a 0,35 s |
| Pausa na vírgula | 0,12 a 0,25 s |
| Pausa entre itens do staccato | 0,25 a 0,32 s |
| Ênfase | na primeira palavra de conteúdo da frase |

```bash
mlx_whisper tomada.wav --model mlx-community/whisper-large-v3-turbo --language pt \
  --word-timestamps True --output-format json --output-dir palavras
uv run --with numpy --with praat-parselmouth python scripts/voz_regua.py tomada.wav palavras/tomada.json --saida tomada.regua.json
uv run scripts/voz_avaliar.py voz/<id>      # palavras certas e fim de frase
```

## 17.2 O que mais muda a entonação, em ordem

1. **O modelo.** Num teste com o mesmo clone de voz e o mesmo texto, o ElevenLabs v3 saiu lento (3,7 sílabas por segundo), achatado (10 semitons) e com pausas de 0 a 1,5 s. O v4, com o texto dirigido, saiu dentro da régua em tudo (4,9 sílabas por segundo, 14 semitons, todas as afirmações descendo, pausas de 0,3 s). Antes de mexer em qualquer outra coisa, teste o modelo mais novo.
2. **A performance de origem.** No clone instantâneo e na troca de voz (speech to speech), o modelo copia a leitura que recebe. Uma amostra de clone gravada calma e lenta gera anúncio calmo e lento. Grave 1 a 2 minutos **no estilo do anúncio**.
3. **Quebra de frase.** Uma ideia por frase. Em lista, ponto e não vírgula: "Mistura. Assa. Embala." Cada item ganha a própria queda.
4. **Pontuação no fim.** Ponto final em toda afirmação. Nada de "!" no staccato e nada de cauda do tipo "Tá?".
5. **Uma ênfase por frase**, em CAIXA ALTA na primeira palavra de conteúdo. Duas ou mais achatam de novo.
6. **Tags de direção** (v3 e v4): uma por ideia, como `[serious]`, `[short pause]` e `[rushed]` antes do staccato.
7. **Contexto.** O roteiro inteiro numa chamada. No v4, para refazer um trecho sem quebrar a melodia, use `previous_request_ids` ou `previous_text`/`next_text`.
8. **Parâmetros.** `language_code: "pt"`, estabilidade 0,5 (0,3 dá mais variação entre tomadas) e semente registrada.

Exemplo de texto dirigido:

```
[serious] Você ABRIU mais cedo. Mas a FILA continua igual. [short pause]
Enquanto você põe mais gente no balcão, a padaria da esquina TIROU gente do balcão.
E COMO ela resolveu? [short pause] Pôs um forno novo, com timer, no meio da cozinha.
[rushed] MISTURA. ASSA. EMBALA. ENTREGA. [short pause] E FECHA. [short pause] SOZINHO.
```

## 17.3 Teste A/B

```bash
uv run scripts/voz_dirigida.py amostras <voice_id> <rotulo> --texto "$LIMPO" --texto-dirigido "$DIRIGIDO" \
  --presets v3-dirigida,v4-limpa,v4-dirigida,v4-solta --pasta voz/<id>-ab
```

1. Gere o roteiro **inteiro** (o v3 e o v4 ficam instáveis abaixo de ~250 caracteres) em 4 a 8 variações: modelo, direção e 2 a 4 vozes.
2. Passe todas pela régua e descarte as que reprovam.
3. Monte a escuta às cegas: a referência primeiro, como âncora, e depois só as aprovadas, com letras no lugar dos nomes.
4. Quem pediu o anúncio responde, para cada letra: soa brasileiro de verdade? toda frase termina firme? pararia o scroll com isso?
5. A vencedora vira o padrão do lote. Ouça 1 anúncio inteiro antes de gerar o resto.

Custo de referência: cada variação de um roteiro de 20 s gasta cerca de 350 caracteres. Um lote de 30 anúncios com 3 tomadas cada fica entre 40 e 55 mil caracteres.

## 17.4 Pronúncia de siglas e palavras estrangeiras

O Whisper escreve a palavra certa mesmo quando a voz a pronuncia errado, então a fidelidade de texto não pega esse defeito. Duas camadas resolvem:

1. **Grafia de pronúncia no texto dirigido.** `scripts/voz_dirigir.py` troca a palavra pela grafia que a voz lê certo (tabela `PRONUNCIA`). A tela do filme continua com a grafia normal. Medido: escrito "IA", o Eleven v4 às vezes diz "ii" ou "iê"; escrito "i-á", ele diz /i/ e depois /a/ aberto. "IA", "I.A." e "I A" geram o mesmo áudio, byte a byte.
2. **Checagem acústica de cada tomada.** `scripts/voz_pronuncia.py` mede os formantes da palavra: "i-á" tem de começar em /i/ (F1 < 380 Hz, F2 > 1800 Hz) e chegar a /a/ aberto (F1 ≥ 560 Hz, F2 ≤ 1650 Hz). O `voz_lote.py` descarta a tomada que falhar.

Para uma palavra nova na tabela: gere a mesma frase com 4 a 6 grafias, mesma voz e mesma semente, meça e fique com a que passa em todas as ocorrências.

**Armadilhas dos conferidores** (achadas no lote de 30, em 03/12):
- **Junção das palavras do Whisper.** Cada palavra já vem com o espaço do começo; uma palavra sem espaço é continuação da anterior ("e" + "-mail", "R$ 2" + ".000"). Junte sem acrescentar espaço.
- **Números, moeda e coloquial.** O roteiro diz "onze", "dois mil reais", "tava"; o Whisper escreve "11", "R$ 2.000", "estava". O `voz_avaliar.py` compara tudo por extenso.
- **Grafias que o Whisper parte.** "i-á" volta como "IA", como "i" + "á" ou, depois de "a", como "aí há". O `voz_pronuncia.py` reconhece as três formas. Uma checagem que não acha a palavra aprova sem medir, então confira o número de ocorrências.
- **A nota não pune critério sem medida.** Um texto sem vírgula não tem "pausa de vírgula". E faixa de tom acima do teto, comum em roteiro de perguntas e respostas, pesa a metade da faixa abaixo do piso.
- **Diretor automático em roteiro de perguntas e respostas.** Caixa alta em toda frase curta achata a melodia. Escreva a direção à mão, com uma ênfase a cada duas ou três frases (`direcao_manual` no roteiro).

## 17.5 Nunca faça

- Acelerar a voz, encurtar pausa ou emendar tomadas na edição. Soa artificial. O filme se ajusta à fala, não o contrário.
- Aprovar pela régua sozinha. Ela descarta o defeito; quem aprova é o ouvido.
- Usar vozes de biblioteca que imitam pessoas reais.
