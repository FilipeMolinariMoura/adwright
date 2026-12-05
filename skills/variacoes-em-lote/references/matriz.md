# Matriz de variações

Extrato de `docs/15-engenharia-reversa.md` §15.6 e §15.8. Estrutura da referência pode ser reaproveitada; frase, não.

## Molde x eixos

| Eixo | Exemplos neutros | Quando variar |
|---|---|---|
| Dor | fila no balcão, agenda vazia, estoque parado | teste de mensagem |
| Nicho | padaria, academia, ótica | mesmo molde para outro público |
| Mecanismo | assinatura semanal, retirada na loja, pacote | teste de oferta |
| Cena do gancho | mão abrindo a porta, tela do celular, produto em close | teste de retenção |
| Técnica | tema (`--tema escuro`), estilo (`--estilo impacto`), voz (`--voz`) | mesma fala, outra cara |

Regra: um eixo por variação. A primeira de cada molde é um clone quase literal.

## Nomes

- `id` do roteiro: `<molde>-<nicho>-<eixo>` (`m1-padaria-fila`).
- Pasta: `criativos/<lote>/<id>`. Variante técnica: `<pasta>-<sufixo>` (`variante.py` cria assim).
- Arquivo final: `<id>-<variacao>.mp4`, sem espaços nem acentos.

## Controle

- Cada criativo tem `fonte` para cada afirmação. Depoimento, número de clientes e resultado só se existirem e tiverem fonte.
- Um quadro de controle (id, estado, nota da voz, saída do `checar`, crítica por amostra) mostra o que falta.
- Defeito achado na amostra é defeito do molde: corrija o molde e regenere os filmes afetados.
