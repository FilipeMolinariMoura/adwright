# Checklist de entrega

Versão resumida de `templates/checklist-entrega.md`.

## Técnico
- [ ] 1080x1920 (9:16), H.264, `yuv420p`
- [ ] 30 ou 60 fps (final em 60)
- [ ] Áudio AAC presente
- [ ] -14 LUFS (+-1), pico real <= -1 dBTP: `npm run checar -- <arquivo>` dá PASSA
- [ ] Duração igual à do briefing
- [ ] Nome `<id>-<variacao>.mp4`, sem espaços nem acentos

## Conteúdo
- [ ] Narração igual ao roteiro aprovado (fidelidade 1,0)
- [ ] Voz aprovada de ouvido por uma pessoa
- [ ] Toda afirmação com fonte registrada
- [ ] Ortografia e acentos de todo texto na tela
- [ ] Nada importante nas zonas de interface
- [ ] CTA falado e CTA na tela batem com a campanha
- [ ] Crítica com todos os critérios >= 8; exceções escritas
- [ ] Crítico independente avaliou a última versão

## Direitos
- [ ] Licença comercial da voz
- [ ] Fontes liberadas para vídeo
- [ ] Logos, marcas e telas autorizados
- [ ] Trilha e efeitos sem licença de terceiros

## Pacote
- [ ] `entrega/finais/` com os vídeos
- [ ] Capa de cada vídeo, se a plataforma pedir
- [ ] Página de aprovação atualizada
- [ ] Arquivos com direitos de terceiros fora de repositório público
