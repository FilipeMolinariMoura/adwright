#!/usr/bin/env bash
# trava-render.sh: roda um comando pesado (render) com uma trava global: um por vez, mesmo com vários agentes.
#
# uso: scripts/trava-render.sh <comando> [args...]
#   ex.: skills/variacoes-em-lote/scripts/trava-render.sh node fabrica.mjs final criativos/lote/c01
# Variáveis: FABRICA_TRAVA (pasta da trava; padrão ${TMPDIR:-/tmp}/fabrica-render.lock), FABRICA_ESPERA (segundos entre
# tentativas; padrão 5). Se o dono da trava morreu, ela é refeita. Sai com o código do comando.
set -uo pipefail
if [[ $# -lt 1 || "$1" == "-h" || "$1" == "--help" ]]; then
  sed -n '2,8p' "$0" | sed 's/^# \{0,1\}//'
  [[ $# -lt 1 ]] && exit 1 || exit 0
fi
TRAVA="${FABRICA_TRAVA:-${TMPDIR:-/tmp}/fabrica-render.lock}"
ESPERA="${FABRICA_ESPERA:-5}"
until mkdir "$TRAVA" 2>/dev/null; do
  dono="$(cat "$TRAVA/pid" 2>/dev/null || true)"
  if [[ -n "$dono" ]] && ! kill -0 "$dono" 2>/dev/null; then rm -rf "$TRAVA"; continue; fi
  echo "trava ocupada (pid ${dono:-?}); aguardando ${ESPERA}s..." >&2
  sleep "$ESPERA"
done
echo $$ > "$TRAVA/pid"
trap 'rm -rf "$TRAVA"' EXIT INT TERM
"$@"
