# Caminhos

Proponha um só, numa frase, com o custo.

| Caminho | Voz | Música e efeitos | Imagem | Custo | Quando |
|---|---|---|---|---|---|
| Grátis | Kokoro, no próprio computador (`scripts/voz_kokoro.py`) | sintetizados (`scripts/trilha.py` e `sfx.mjs`) | filme em código, 2D ou 3D | zero | primeira vez, teste, volume, orçamento zero |
| Pago | ElevenLabs, voz dirigida e medida (`scripts/voz_dirigida.py`) | trilha por IA opcional (`scripts/trilha_eleven.py`) | igual | assinatura da voz (anúncio pago pede plano comercial) | anúncio que vai receber verba, voz com mais naturalidade |
| Misto | grátis para rascunho e roteiro, pago só na voz final | sintetizada | igual | créditos de voz só nas versões aprovadas | a maioria dos casos |

Frase modelo: "Pelo que vi, você não tem chave de voz paga. Proponho começar pelo caminho grátis: eu faço o roteiro e uma prévia com a voz do computador, você aprova, e só depois decidimos se vale pôr a voz paga."

Regras:
- Sem chave de voz detectada, proponha o grátis e mostre como pôr a chave depois, se quiser.
- Com chave de voz, proponha o misto: rascunho grátis, voz paga na versão aprovada.
- A voz paga gasta créditos por caractere: diga o gasto aproximado antes (cerca de 350 caracteres por variação de 20 s) e use `--dry-run` primeiro.
- Caminho grátis não é caminho ruim: a imagem e a mixagem são as mesmas; muda a naturalidade da voz.
