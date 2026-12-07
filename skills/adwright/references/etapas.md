# Etapas do método e as skills de cada uma

Extrato de `docs/01-metodo.md` e `HANDOFF.md` §3. Cada etapa grava um arquivo que a próxima lê; cada portão é uma condição objetiva.

| # | Etapa | Skill | Sai | Portão |
|---|---|---|---|---|
| 1 | Briefing | comecar, adwright | `briefing.md` (modelo: `templates/briefing.md`) | produto, público, dor, CTA e telas reais confirmados |
| 2 | Referências | engenharia-reversa | ficha, decupagem, sistema | cada regra com número de partida |
| 3 | Roteiro | roteiro-e-copy | `roteiros.json` (modelo: `templates/roteiro.json`) | PARE: texto aprovado antes da voz |
| 4 | Voz dirigida | voz-dirigida | tomadas em `voz/<id>/` | PARE: tom aprovado de ouvido |
| 5 | Narração no tempo | voz-dirigida, edicao | `audio/vo.wav` e `vo.json` | todas as palavras achadas, nenhuma frase cortada |
| 6 | Look-dev | identidade-visual, 3d-fotorrealista | 3 a 4 quadros de estilo e teste de 4 s | PARE: quadros aprovados |
| 7 | Filme | motion-2d ou 3d-fotorrealista, edicao | `film.js` | todo corte sai de uma palavra |
| 8 | Som | som | `music.wav`, `sfx.wav`, `mix.wav` | -14 LUFS, pico <= -1 dBTP, cama audível nos vãos |
| 9 | Crítica | critica-e-qualidade | lista de correções numéricas | todos os critérios >= 8 |
| 10 | Render, variações, entrega | variacoes-em-lote, entrega | `entrega/finais/*.mp4` | `npm run checar` passa |

## Escolha do motor

| Motor | Use quando |
|---|---|
| 2D (`lib/cena.js`) | interface de aplicativo, tipografia cinética, muitas variações, render de poucos minutos |
| 3D (`lib/3d/`) | aparência de filme de produto: objeto, luz de estúdio, lente; render de dezenas de minutos |

## Pastas

- `criativos/<cliente>/`: briefing, marca, referências, roteiros e uma pasta por filme (fora do git).
- `voz/<id>/`: tomadas e `texto.txt`. `entrega/previas/` e `entrega/finais/`: saídas.
- Chaves só no `.env` (modelo em `.env.example`).

## Custo

Agentes executores num modelo mais barato com brief fechado; o orquestrador revisa por amostra.
