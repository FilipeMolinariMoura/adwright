# Brief do agente por filme

Um agente por filme. O brief é fechado: o agente não decide estrutura, só executa.

```
Você produz UM filme: <criativos/lote/ID>.
Escreva só dentro dessa pasta. Não edite lib/, o filme-base nem outra pasta de filme.

Entrada: <roteiro do id em roteiros.json>, voz aprovada <voz/ID/take.wav>, molde <pasta-base>.

Passos, nesta ordem:
1. bash skills/variacoes-em-lote/scripts/confere-pasta.sh <pasta>   (deve imprimir PASS)
2. uv run scripts/vo_montar.py <pasta> <take.wav> --tempo 1.0 --pausa-max 5
3. uv run scripts/inicios.py <pasta>
4. node fabrica.mjs audio <pasta>
5. bash skills/variacoes-em-lote/scripts/trava-render.sh node fabrica.mjs final <pasta>
6. npm run checar -- entrega/finais/<nome>.mp4

Repita o passo 1 antes de cada passo. Pare e avise se algum passo falhar duas vezes.
Devolva: caminho do mp4, saída do checar, nota da voz.
```

Regras:
- O orquestrador roda a conferência de cópia e aprova a amostra de roteiros antes de liberar os agentes.
- Quem renderiza usa sempre a trava; passos leves (roteiro, voz, inícios, mixagem) rodam em paralelo.
- Agentes executores podem usar um modelo mais barato; o orquestrador revisa uma amostra.
