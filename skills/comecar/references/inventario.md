# Inventário em linguagem simples

Pergunte só o que a detecção não respondeu. Uma mensagem, no máximo cinco perguntas, com exemplos.

## Perguntas (use as palavras da pessoa)
1. **O que você quer fazer?** Um anúncio novo, um vídeo para o feed, um vídeo igual a outro que você viu (mande o arquivo ou o link), ou vários de uma vez (quantos?).
2. **O que é, para quem e qual é a ação?** O produto ou serviço, quem compra, e o que a pessoa deve fazer ao ver (chamar no WhatsApp, comprar, agendar).
3. **O que você já tem?** Logo, cores, fotos ou telas reais do produto, textos, depoimentos que existem de verdade, vídeos de referência.
4. **Onde vai ser publicado?** Meta (Instagram e Facebook), TikTok, Google, só orgânico. Isso decide o formato e a duração.
5. **Quanto quer gastar?** Caminho grátis (voz do computador, música sintetizada) ou pago (voz mais natural por assinatura).

Não pergunte: sistema operacional, programas instalados, chaves já presentes, conectores abertos. Isso é detectado.

## Arquivo `criativos/<cliente>/inventario.md`
```
# Inventário
Data:
Quer: (anúncio / feed / igual a um vídeo / lote de N)
Produto, público, ação:
Plataformas e formato: (9:16, duração)
Tem: logo [ ] cores [ ] telas reais [ ] fotos [ ] textos [ ] referências [ ]
Ambiente: (resultado do verificar, em uma linha)
Chaves presentes: (só os nomes)
Conectores: (o que apareceu na sessão)
Caminho combinado: (grátis / pago / misto) e por quê
Quem aprova: (de ouvido e de olho)
```
Material do cliente fica em `criativos/<cliente>/`, fora do git. Chaves só no `.env`.
