# Formatos e zonas seguras

Extrato de `docs/08-qualidade-e-solucao-de-problemas.md` §8.3 e de `templates/checklist-entrega.md`.

## Feed vertical (padrão)

| Item | Valor |
|---|---|
| Resolução | 1080x1920 (9:16) |
| Quadros | 60 fps no final, 30 fps na prévia |
| Vídeo | H.264, `yuv420p`, CRF 16 |
| Áudio | AAC, -14 LUFS integrado (+-1), pico real <= -1 dBTP |
| Nome | `<id>-<variacao>.mp4`, sem espaços nem acentos |

`npm run checar -- <arquivo>` confere resolução, fps, pixel, áudio, loudness e pico.

## Zonas seguras (9:16, 1080x1920)

| Zona | Regra do método |
|---|---|
| Base | nada importante nos 380 px de baixo |
| Topo | nada importante na faixa de cima |
| Laterais | margem >= 60 px; texto nunca cortado na borda |

Valores conservadores para redes sociais, quando o filme será anunciado: topo 250 px, base 430 px, lado direito 150 px. São convenção: confira a especificação atual da plataforma antes de subir.

Como conferir: gere a folha de contato (`uv run scripts/folha_contato.py <arquivo>`), desenhe as faixas por cima e veja o que cai dentro.

## Filme para apresentação (projetor ou reunião)

| Item | Valor |
|---|---|
| Resolução | 1920x1080 (16:9), 60 fps |
| Cópia para celular | 1280x720, para mensageiros não estragarem na compressão |
| PDF | montado a partir de PNG dos slides, nunca "imprimir em PDF" do navegador |

Cópia de 720p (do filme 16:9):

```bash
ffmpeg -i entrega/finais/<id>.mp4 -vf scale=1280:720 -c:v libx264 -crf 20 -pix_fmt yuv420p -c:a copy entrega/finais/<id>-720p.mp4
```

Quadro de capa (instante em segundos):

```bash
ffmpeg -ss 1.2 -i entrega/finais/<id>.mp4 -frames:v 1 entrega/finais/<id>-capa.png
```

O "imprimir em PDF" do Chromium transforma sombras desfocadas em imagens com máscara, que o leitor de PDF de celular mostra como caixas cinza. Renderize cada slide em PNG, junte os PNG num PDF e abra no celular antes de enviar.

## Loudness

- Alvo -14 LUFS integrado, tolerância +-1, pico real <= -1 dBTP.
- A correção vem da mixagem (skill [som](../../som/SKILL.md)), não de um reencode final.
- Mude `ALVO_LUFS` e `TOL_LUFS` só quando a plataforma pedir outro alvo.
