#!/usr/bin/env bash
# confere-pasta.sh: antes de rodar qualquer etapa de um filme do lote, confirma que os arquivos dele só apontam para a própria pasta.
#
# uso: scripts/confere-pasta.sh <pasta-do-filme> [arquivo-extra ...]
# Procura em index.html, film.js, film.json, trilha.json e roteiro.json (mais os arquivos extras, por exemplo um script de
# lote) referências a criativos/<outro> ou exemplos/<outro>. Sai com 1 se achar alguma que não seja a própria pasta.
set -uo pipefail
if [[ $# -lt 1 || "$1" == "-h" || "$1" == "--help" ]]; then
  sed -n '2,6p' "$0" | sed 's/^# \{0,1\}//'
  [[ $# -lt 1 ]] && exit 1 || exit 0
fi
PASTA="${1%/}"; shift
[[ -d "$PASTA" ]] || { echo "pasta não encontrada: $PASTA" >&2; exit 1; }
ABS="$(cd "$PASTA" && pwd)"
NOME="$(basename "$ABS")"
PAI="$(basename "$(dirname "$ABS")")"
falhas=0
arquivos=()
for f in index.html film.js film.json trilha.json roteiro.json; do [[ -f "$ABS/$f" ]] && arquivos+=("$ABS/$f"); done
for f in "$@"; do [[ -f "$f" ]] && arquivos+=("$f"); done
for f in "${arquivos[@]}"; do
  while IFS= read -r achado; do
    [[ -z "$achado" ]] && continue
    pasta="${achado##*/}"
    if [[ "$pasta" != "$NOME" ]]; then
      echo "FAIL  $(basename "$f"): aponta para '$achado' (a pasta deste filme é $PAI/$NOME)"; falhas=$((falhas + 1))
    fi
  done < <(grep -oE "(criativos|exemplos)/([A-Za-z0-9_.-]+/)*[A-Za-z0-9_-]+" "$f" | sed -E 's#^(criativos|exemplos)/##' | awk -F/ '{print $NF}' | sort -u)
done
if [[ $falhas -gt 0 ]]; then echo "$falhas referência(s) para fora da pasta"; exit 1; fi
echo "PASS  $PAI/$NOME: nenhuma referência para outra pasta"
