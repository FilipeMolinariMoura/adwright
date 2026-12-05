# A cadeia do som

Extrato de `docs/13-som.md`.

```
vo.json --> filme --> eventos (HITS) --> sfx.mjs --> sfx.wav --+
   |                                                           +--> mix.mjs --> mix.wav (-14 LUFS)
   +--> trilha.json --> trilha.py --> music.wav + beats.json --+
                                                  vo.wav -----+
```

| Peça | Faz | Entrada | Saída |
|---|---|---|---|
| `scripts/trilha.py` | compõe a cama sob a narração | `trilha.json` | `audio/music.wav`, `beats.json` |
| `sfx.mjs` (motion-reel) | sintetiza cada efeito no instante do evento | lista de eventos | `audio/sfx.wav` |
| `mix.mjs` (motion-reel) | soma voz, música e efeitos, abaixa a música sob a voz, masteriza | os três | `audio/mix.wav` |

`trilha.json`: `{ "dur": 33.9, "reveal": 1.78, "cta": 27.16, "hits": [2.26, 16.62], "mood": "energetico" }`. Os valores saem do seu `vo.json`.

## Linha de efeito

```js
[T.editor, 'tampa fecha', 'thud', { gain: 0.5 }],
[T.segundo - 0.36, 'giro', 'whoosh', { len: 0.65, from: 400, to: 2800, gain: 0.5 }],
[T.fim + 0.14, 'acorde final', 'impact', { gain: 0.6 }],
```

Opções de `opts`: `gain`, `pan` (-1 a 1), `pitch`, `to`, `len`, `anchor` (start, peak, end), `verb`. Paleta: pop, click, tick, thud, whoosh, riser, swell, crash, sub, impact, bell, coins, blip, tok, boing, type. Riser e swell terminam NO evento; whoosh tem o pico nele.

## Situações e escolhas

| Situação | Escolha |
|---|---|
| Vários deslizes pequenos seguidos | um deslize só, da esquerda para a direita |
| Golpe perto de palavra-chave | logo depois da palavra, nunca em cima |
| Corte seco | um clique leve em cada corte |
| Subida antes do CTA | começa uns 1,2 s antes |
| Giro na tela | o deslize dura o que o giro dura |
| Cartão final | acorde logo depois da última palavra, cama até o fim, sino de marca depois do CTA |

## Regras

1. Todo evento visual tem som e todo som se ouve.
2. Nenhum golpe em cima de palavra; sob a fala o pico de qualquer efeito fica perto de -8 dBFS.
3. O som dura o que a imagem dura.
4. O impacto vai no início audível da palavra.
5. Quase silêncio de 150 a 250 ms antes da virada.
6. A música respira nos vãos: de 10 a 15 LU abaixo da voz, e não mais.
7. O filme não acaba quando a voz acaba.
8. Master em -14 LUFS e pico <= -1 dBTP.

## Medidas

| Pergunta | Como |
|---|---|
| Padrão de entrega | `npm run checar -- <mp4>` (filtro `ebur128` do ffmpeg) |
| Voz parelha | `medir_vaos.py` (diferença entre frases) |
| Música existe nos vãos | `medir_vaos.py [--passa-alta 300]` |
| Efeitos se ouvem | `medir_vaos.py --efeitos t,t` |
| Efeito cobre palavra | início do efeito contra `assets/onsets.json` |
| Som cai no quadro | `sync.py` do motion-reel (`node render.mjs --film <f> --hits && uv run sync.py <f>`) |

## Música paga (ElevenLabs Music)

`musica.json` descreve a música em seções (cada uma com no mínimo 3000 ms). `trilha_eleven.py gerar` cria as tomadas; `alinhar` mede a virada (maior salto de energia no começo) e o impacto final, leva-os para `reveal` e `cta` e estica cada trecho sem mudar o tom. Esticamento acima de `--max-esticar` (0,08) vira esticamento único, com aviso. A medição alinha, o ouvido aprova. O áudio não vai para o repositório.

## Ir além

Estéreo e panorama dos efeitos para fone; equalização leve para aproximar o brilho de duas vozes; escuta final no celular.
