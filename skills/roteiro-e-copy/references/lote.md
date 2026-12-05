# Lote de roteiros

Extrato de `docs/15-engenharia-reversa.md` §15.6 e do `HANDOFF.md`.

## Molde x eixos

O molde é a estrutura de uma referência (ou sua) com o tempo de cada bloco, sem o texto dela. Exemplo de molde de 20 s:

| Bloco | Tempo | Função |
|---|---|---|
| Paradoxo | 0 a 3,5 s | esforço sem resultado que o espectador sente |
| Inimigo | 3,5 a 8 s | o concorrente está ganhando; tira a culpa do espectador e cria urgência |
| Pergunta-ponte | 8 a 9 s | abre a lacuna de curiosidade; marca a virada |
| Mecanismo | 9 a 13 s | concreto e específico, nunca genérico |
| Staccato | 13 a 19 s | verbos de trabalho, cada um com prova visual |
| Fecho | 19 a 20 s | uma palavra que retoma o gancho |

Eixos que variam, um de cada vez: a dor, o nicho (padaria, academia, ótica), o mecanismo, a cena do gancho.

## Passos

1. Escreva o molde e o `roteiros.json` com um criativo por combinação (`id` com o molde e o eixo, por exemplo `m1-padaria-dor-fila`).
2. O primeiro de cada molde é um clone quase literal, para calibrar a produção contra a referência.
3. Rode `python3 scripts/conferir_copia.py roteiros.json refs/*.json` e reescreva tudo que sair na lista.
4. Aprove a amostra (3 a 5 roteiros) antes de escrever o resto.
5. Entregue o lote a [variacoes-em-lote](../../variacoes-em-lote/SKILL.md): um agente por filme, que só escreve na própria pasta; render pesado por vez.

## Regras do lote

- Cada criativo tem `fonte` para cada afirmação.
- Depoimento, número de clientes e resultado só se existirem e tiverem fonte.
- Antes de rodar qualquer etapa em lote, confira que o script aponta para a própria pasta do filme.
