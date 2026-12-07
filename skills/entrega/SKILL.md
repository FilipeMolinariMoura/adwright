---
name: entrega
description: Final packaging and check of ad and organic videos: vertical 9:16 spec (1080x1920, H.264, yuv420p, AAC, 60 fps final), -14 LUFS with true peak <= -1 dBTP, safe zones for platform interface, naming, poster frame, presentation copies (16:9, 720p for messaging apps, PDF built from PNG slides) and the delivery checklist. Use when the user asks "entrega", "exporta o vídeo", "formato para Reels", "zona segura", "checar o arquivo", "pronto para subir", "nome do arquivo", "capa do vídeo", "cópia para WhatsApp", "PDF da apresentação", "pacote final", "o arquivo passa?". For judging quality use critica-e-qualidade; for fixing loudness use som.
metadata:
  short-description: "Confere e empacota o vídeo final: formato 9:16, volume, zonas seguras, nome e PDF. Use em "entrega", "pronto para postar", "confere o arquivo final"."
---

# Entrega

## Purpose
Turn an approved film into files that upload cleanly, play on every phone and pass a measured check, with names and a package the client can use.

## When to use / not use
- Use after [critica-e-qualidade](../critica-e-qualidade/SKILL.md) approved the last version, or to check any MP4 against the spec.
- Quality of picture, cut or voice: [critica-e-qualidade](../critica-e-qualidade/SKILL.md). Loudness mix: [som](../som/SKILL.md). Safe-zone layout in the film: [edicao](../edicao/SKILL.md).
- Many files at once: run the checks on all, naming per [variacoes-em-lote](../variacoes-em-lote/SKILL.md).

## Inputs
- Final MP4 files in `entrega/finais/` (or the path the user gives).
- Platform and format: vertical feed (default) or presentation (projector, meeting).
- Approved script text, CTA (link, channel), brand and rights information.

## Workflow
1. **Render the final** if only a preview exists: `node fabrica.mjs final <film>` (60 fps). Check the file date with `ls -l` before opening it.
2. **Check the file**: `npm run checar -- entrega/finais/<file>.mp4`. Fix every FALHA at its source (loudness in [som](../som/SKILL.md), format in the render) and render again; never patch the number by re-encoding only.
3. **Safe zones**: put a contact sheet over the platform zones ([references/formatos.md](references/formatos.md)). Nothing important in the bottom 380 px or the top strip; side margin at least 60 px; no cropped text.
4. **Content**: spoken text equals the approved script; spelling and accents on every on-screen text; spoken CTA and on-screen CTA match the campaign link or channel.
5. **Rights**: voice license for commercial use, fonts that allow video, logos and screens used with permission, no invented testimonial or result.
6. **Name** files `<id>-<variation>.mp4`: no spaces or accents (`c01-escuro.mp4`).
7. **Poster** (cover frame) if the platform asks: pick the frame by hand from the contact sheet, export a PNG.
8. **Presentation copies** when the film goes to a projector or meeting: see [references/formatos.md](references/formatos.md).
9. **Package**: finals in `entrega/finais/`, posters, the approval page, the filled critique sheet. Assets with third-party rights stay out of public repositories.
10. **STOP**: the user watches the file on a phone and confirms it is the right one.

## Quality gates
`npm run checar -- <file>` evaluates the first six lines and prints PASSA or FALHA per file.

| Gate | PASS | FAIL | Command |
|---|---|---|---|
| Resolution | 1080x1920 (9:16) | other | `npm run checar -- <f>` |
| Frame rate | 30 or 60 fps (final at 60) | outside 23.9 to 60 | same |
| Pixel format | yuv420p, H.264 | other | same |
| Audio | an audio track, AAC | none | same |
| Loudness | -14 LUFS integrated (+-1) | outside | same |
| True peak | <= -1.0 dBTP | above | same |
| Safe zone | nothing important in the bottom 380 px or the top strip; margins >= 60 px | any | contact sheet over the zones |
| Duration | matches the brief | off | `ffprobe -v error -show_entries format=duration -of csv=p=0 <f>` |
| Text | narration equals the approved script (fidelity 1.0), spelling checked | any difference | `uv run scripts/voz_avaliar.py voz/<id>` |
| Critique | all criteria 8 or more, last version judged by independent critics | missing | [critica-e-qualidade](../critica-e-qualidade/SKILL.md) |
| Rights | voice, fonts, logos, screens cleared | unknown | checklist |

## Talking to the user
Say "vou conferir se o arquivo está no formato certo para o Instagram, TikTok e Meta e se nada importante fica escondido pelos botões da plataforma". Report PASSA or FALHA in one line per item and what you will fix. Deliver the file path and ask the person to watch it on their phone.

## Tools & scripts
- Run: `node ${CLAUDE_PLUGIN_ROOT}/fabrica.mjs final <film> [--saida FILE.mp4]` (60 fps final; check the file date after).
- Run: `node ${CLAUDE_PLUGIN_ROOT}/fabrica.mjs checar entrega/finais/<file>.mp4` (format, loudness, peak; PASSA or FALHA).
- Run: `uv run ${CLAUDE_PLUGIN_ROOT}/scripts/folha_contato.py <file.mp4> --n 12` (contact sheet to check safe zones).
- Run: `python3 ${CLAUDE_PLUGIN_ROOT}/scripts/util/pagina_aprovacao.py [roteiros.json] [saida.html]` (approval page).
- Run: `node ${CLAUDE_PLUGIN_ROOT}/scripts/util/html2pdf.mjs <in.html> <out.pdf> ["footer"]` (HTML to PDF).
- Run: `node ${CLAUDE_PLUGIN_ROOT}/scripts/util/svg2png.mjs <in.svg> <out.png> [height]` (SVG to PNG).
- Checklist: `${CLAUDE_PLUGIN_ROOT}/templates/checklist-entrega.md`. `checar_entrega.sh` reads `ALVO_LUFS` (default -14) and `TOL_LUFS` (default 1); keep the defaults for delivery.

## Pitfalls
- Opening an old file: a render that failed leaves the previous MP4 in place. Check the date.
- Fixing loudness only at the last encode: true peak and the voice-to-bed balance break. Remix in [som](../som/SKILL.md), then render.
- Trusting platform zone numbers from memory: they are conventions and change. Use the conservative values in the reference and recheck the platform's current spec.
- A PDF from the browser's "print to PDF": soft shadows become masked images that show as gray boxes on phone and Preview. Render each slide to PNG and build the PDF from the PNGs; open it on a phone before sending.
- Messaging apps recompress heavy files: send the 720p copy there.
- A spoken CTA that differs from the on-screen CTA, or a link that is not the campaign's.
- Third-party logos (message apps, stores) without the owner's right: use a generic icon by default and keep a version for ad review.
- Files named with spaces or accents break upload tools and scripts.

## References
- [references/formatos.md](references/formatos.md): specs, safe zones, presentation copies, commands.
- [references/checklist.md](references/checklist.md): the delivery checklist.
- [docs/08 Qualidade e solução de problemas](../../docs/08-qualidade-e-solucao-de-problemas.md).
