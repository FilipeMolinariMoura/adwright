# Pronúncia de siglas e palavras estrangeiras

Extrato de `docs/17-entonacao.md` §17.4. O Whisper escreve a palavra certa mesmo quando a voz a diz errado, então a fidelidade de texto não pega esse defeito.

## Duas camadas

1. **Grafia de pronúncia no texto dirigido.** `scripts/voz_dirigir.py` troca a palavra pela grafia que a voz lê certo (tabela `PRONUNCIA`). A tela continua com a grafia normal. Exemplo: "IA" vai como "i-á" ("IA", "I.A." e "I A" geram o mesmo áudio).
2. **Checagem acústica de cada tomada.** `scripts/voz_pronuncia.py <tomada.wav> <palavras.json>` mede os formantes: "i-á" começa em /i/ (F1 < 420 Hz, F2 > 1800 Hz) e chega a /a/ aberto (F1 > 600 Hz, F2 < 1700 Hz), com pelo menos 70 ms de /a/ e até 1,5 dB abaixo do /i/ (a tônica é o á). Sai com código 1 se falhar. O `voz_lote.py` descarta a tomada que falhar.

Palavra nova na tabela: gere a mesma frase com 4 a 6 grafias, mesma voz e mesma semente, meça e fique com a que passa em todas as ocorrências.

## Armadilhas dos conferidores

- **Junção das palavras do Whisper.** Cada palavra já vem com o espaço do começo; palavra sem espaço é continuação da anterior ("e" + "-mail"). Junte sem acrescentar espaço.
- **Números, moeda e coloquial.** O roteiro diz "onze", "dois mil reais", "tava"; o Whisper escreve "11", "R$ 2.000", "estava". O `voz_avaliar.py` compara tudo por extenso.
- **Grafias que o Whisper parte.** "i-á" volta como "IA", como "i" + "á" ou "aí há". O `voz_pronuncia.py` reconhece as três formas. Uma checagem que não acha a palavra aprova sem medir: confira o número de ocorrências.
- **A nota não pune critério sem medida.** Texto sem vírgula não tem "pausa de vírgula".

## Sigla no fim da frase

O `eleven_v3` tende a engolir a última letra. Escreva a sigla como se fala, ou termine a geração com uma palavra a mais e corte no silêncio antes dela.

## Ética e licença

Não imite pessoas reais; clonar voz exige consentimento. Confira a licença comercial do plano antes de veicular (o plano gratuito não permite). Siga as políticas de conteúdo gerado por IA da plataforma de anúncios.
