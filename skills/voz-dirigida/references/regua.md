# Régua de entonação

Extrato de `docs/17-entonacao.md` §17.1 a §17.3 e de `scripts/voz_nota.py`.

| Medida | Faixa que passa |
|---|---|
| Velocidade | 4,6 a 5,2 sílabas por segundo (140 a 170 palavras por minuto) |
| Faixa de tom (p5 a p95) | 13 a 16 semitons |
| Desvio do tom | 4,0 a 4,8 semitons |
| Fim de afirmação | 100% terminando embaixo, pelo menos 2 semitons abaixo do meio da frase |
| Queda na última palavra | de -4 a -12 semitons |
| Pergunta com "o que, quem, como, quanto" | desce |
| Pergunta de sim ou não | sobe (a única) |
| Pausa entre frases | 0,10 a 0,35 s |
| Pausa na vírgula | 0,12 a 0,25 s |
| Pausa entre itens de lista | 170 a 360 ms |
| Ênfase | na primeira palavra de conteúdo da frase |

A nota (`voz_nota.py`, 0 a 100) pesa: sílabas/s 20, faixa 12, desvio 8, afirmações terminando embaixo 20, queda no fim 8, pausa de frase 12, pausa de vírgula 5, pausa máxima 5; cada afirmação "sobe" tira 10. Critério sem medida (texto sem vírgula) sai da conta. Mínimo: 85.

## O que mais muda a entonação, em ordem

1. **O modelo**: teste o mais novo antes de mexer em qualquer coisa (v4 antes de v3).
2. **A performance de origem**: clone e troca de voz copiam a leitura recebida; grave 1 a 2 minutos no estilo do anúncio.
3. **Quebra de frase**: uma ideia por frase; em lista, ponto e não vírgula ("Mistura. Assa. Embala.").
4. **Pontuação no fim**: ponto final em toda afirmação; sem "!" no staccato; sem cauda tipo "Tá?".
5. **Uma ênfase por frase.** Duas ou mais achatam.
6. **Marcações**: uma por ideia.
7. **Contexto**: o roteiro inteiro numa chamada. Para refazer um trecho sem quebrar a melodia use `previous_request_ids` ou `previous_text`/`next_text` (API da ElevenLabs).
8. **Parâmetros**: `language_code: "pt"`, estabilidade 0,5 (0,3 dá mais variação entre tomadas), semente registrada.

## Teste A/B

1. Gere o roteiro inteiro em 4 a 8 variações (modelo, direção, 2 a 4 vozes): `uv run scripts/voz_dirigida.py amostras <voice_id> <rótulo> --texto "$LIMPO" --texto-dirigido "$DIRIGIDO" --presets v3-dirigida,v4-limpa,v4-dirigida,v4-solta --pasta voz/<id>-ab`.
2. Passe todas pela régua; descarte as reprovadas.
3. Escuta às cegas: a referência primeiro como âncora, depois só as aprovadas, com letras no lugar dos nomes.
4. Quem pediu responde por letra: soa brasileiro de verdade? toda frase termina firme? pararia o scroll?
5. A vencedora vira o padrão do lote. Ouça um anúncio inteiro antes de gerar o resto.

## Nunca

Acelerar, encurtar pausa ou emendar tomadas; aprovar só pela régua; usar voz que imita pessoa real.

## Duas vozes

Iguale o loudness das duas antes de emendar; de-esser de 5 a 9 kHz e compressão suave de 3:1 deixam os níveis de palavra parelhos; troque com propósito (fecho, convite), não frase a frase.
