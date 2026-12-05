# 14. Estudo de caso: A bancada

[← 13. Som](13-som.md) · [Índice](README.md) · Próximo: [15. Engenharia reversa →](15-engenharia-reversa.md)

O exemplo [`exemplos/bancada/`](../exemplos/bancada/) é um anúncio vertical 3D de 35 s, feito só com o kit. Este capítulo ensina a reproduzi-lo e lista as decisões que valem como regra para qualquer filme do mesmo tipo.

## 14.1 Ficha

| | |
|---|---|
| **Formato** | 1080×1920, 60 fps, H.264, 35 s, 16 planos com cortes secos |
| **Motor** | `lib/3d` (three.js, WebGL) |
| **Amostras por quadro** | 128 na prévia (30 fps), 192 no final (60 fps) |
| **Voz** | Narração dirigida; a mesma cena sai com a voz gratuita ([capítulo 3](03-trilha-gratuita.md)) trocando só a voz |
| **Som** | Trilha e efeitos sintetizados em código; −14,0 LUFS, pico ≤ −1 dBTP |
| **Terceiros** | HDRI, textura de madeira e mapa de digitais (CC0); três fontes (OFL) |

## 14.2 Como reproduzir

Com o ambiente instalado ([capítulo 3](03-trilha-gratuita.md)) e `npm run verificar` sem pendências, da raiz do repositório. Os comandos `npm run …` funcionam igual no Windows, no macOS e no Linux.

A narração (`audio/vo.wav`) não está no repositório. Gere a sua seguindo o [capítulo 12](12-voz-dirigida.md) ou a [trilha gratuita](03-trilha-gratuita.md), e monte com `scripts/vo_montar.py`. O `vo.json` do repositório guarda os tempos da narração publicada; com outra voz, ele é refeito e o filme se reposiciona sozinho, porque tudo está preso às palavras.

```bash
npm run contato -- exemplos/bancada        # folha de contato, 2 quadros por plano
npm run audio   -- exemplos/bancada        # eventos, trilha, efeitos e mixagem
npm run previa  -- exemplos/bancada        # 30 fps, 128 amostras -> entrega/previas/
npm run final   -- exemplos/bancada        # 60 fps, 192 amostras -> entrega/finais/
npm run checar  -- entrega/finais/bancada.mp4
```

`previa` e `final` aceitam `--de S --ate S` (só um trecho, em segundos), `--spp N`, `--fps N` e `--sem-audio`. Por exemplo, para revisar só o gancho: `npm run previa -- exemplos/bancada --de 0 --ate 4`.

No macOS e no Linux, os atalhos do `Makefile` fazem o mesmo:

```bash
make final3d FILME=exemplos/bancada       # áudio, render a 60 fps e MP4 em entrega/finais/
make checar ARQS=entrega/finais/bancada.mp4
```

Passo a passo, com o renderizador direto (útil para entender cada etapa):

```bash
# conferir sem áudio: folha de contato e contraste das legendas
node lib/3d/render.mjs --film exemplos/bancada --contact --spp 24
node lib/3d/render.mjs --film exemplos/bancada --contrast

# som: eventos, trilha, efeitos e mixagem
node lib/3d/render.mjs --film exemplos/bancada --meta
uv run scripts/trilha.py exemplos/bancada
node lib/3d/render.mjs --film exemplos/bancada --meta
node vendor/motion-reel/skills/motion-reel/scripts/sfx.mjs exemplos/bancada
node vendor/motion-reel/skills/motion-reel/scripts/mix.mjs exemplos/bancada --no-mux \
  --music-db 2 --duck-threshold 0.08 --duck-ratio 3 --duck-attack 15 --duck-release 350

# final a 60 fps
node lib/3d/render.mjs --film exemplos/bancada --range 0:35 --fps 60 --spp 192 --crf 18 \
  --mp4 entrega/finais/bancada.mp4 --audio exemplos/bancada/audio/mix.wav
```

## 14.3 Decisões que valem como regra

**Roteiro e planos** ([capítulo 7](07-roteiro-e-copy.md))

1. Cada ideia falada vira um objeto físico para a câmera filmar.
2. Gancho com uma ação em 0,5 s e a primeira troca forte de imagem em até 2,5 s.
3. Cada corte cai dois quadros antes da palavra, com o tempo do `vo.json`.
4. O que precisa bater numa palavra (estalo, trava, batida) usa o início audível medido no áudio, porque o tempo da transcrição adianta de 50 a 235 ms.

**Look** ([capítulo 10](10-look-dev.md))

| Elemento | Regra |
|---|---|
| Mundos de luz | Dois, no máximo: um escuro e um claro |
| Fundo claro | Osso quente, com foco de luz e cantos caindo cerca de um stop e meio; ao menos 30% do quadro em osso |
| Contato com o chão | Sombra de contato por objeto: nada flutua |
| Vidro | Transmissão real, com conteúdo atrás para refratar |
| Metal polido | Brilho só do ambiente, sem pontinhos de luz pontual |
| Telas | Só conteúdo real; cada variação mostra o que a legenda diz |
| Legendas | Uma linha de base fixa; o assunto fica fora da faixa da legenda |
| Contraste | Medido no quadro renderizado: tinta e acento acima de 4,5:1 (WCAG) |

**Montagem e movimento**

- A virada do gancho resolve em 2 quadros, no início audível da palavra.
- Giro de objeto com curva agressiva: 25° restantes a 80 ms da trava, sobressalto de 6° e assentamento.
- Tecla ou botão: afunda, segura, solta e acende; o foco sobe para o resultado.
- O CTA fica na tela por pelo menos 0,6 s, tempo de leitura.
- Cartão final com acorde, cama de música e câmera ainda em movimento.

**Voz** ([capítulo 12](12-voz-dirigida.md))

- Aprove o tom em amostras curtas antes da narração inteira.
- Marcações de tom por frase (`[serious]`, `[curious]`, `[amazed]`) e `language_code: "pt"` quando o motor aceita.
- Vozes diferentes emendadas com pausa de 0,36 s, niveladas em −19,6 LUFS e postas no tempo com `vo_montar.py --tempo 1.10`.

**Som e render** ([capítulo 13](13-som.md))

- Cada efeito preso ao mesmo instante que move a imagem.
- Música de 9 a 15 LU abaixo da voz nos intervalos; master em −14 LUFS, pico ≤ −1 dBTP.
- Antes do render final, dois críticos independentes (imagem; montagem e som) veem a prévia sem o histórico da construção ([capítulo 8](08-qualidade-e-solucao-de-problemas.md)).

## 14.4 O que este caso ensina

1. **Prenda tudo à palavra.** Corte, foco, luz, objeto e som saem do mesmo tempo. Troque a voz e o filme se reposiciona.
2. **Transforme o roteiro em objetos.**
3. **Aprove o look barato.** Quatro quadros de estilo antes de qualquer render longo.
4. **Dirija a voz.** Tom em amostras curtas, depois a narração inteira.
5. **Meça o que importa.** Contraste, nível da música nos respiros, nível dos efeitos, loudness.
6. **Use um crítico independente.** Quem constrói não aprova sozinho.
7. **Escreva os números.** Lente, abertura, tempos e níveis registrados tornam o filme reproduzível.

---

Próximo: [15. Engenharia reversa →](15-engenharia-reversa.md) · [Referências](referencias.md)
