#!/bin/sh
# Compila el manuscrito del libro 1 en un solo archivo, sin front-matter ni bitácoras,
# para la lectura ciega (frente H) y para medir la prosa real con `wc -w`.
# Uso: sh _trabajo/compilar.sh  → escribe _trabajo/manuscrito-libro-1.md y la cuenta por capítulo.
cd "$(dirname "$0")/.." || exit 1
OUT=_trabajo/manuscrito-libro-1.md
: > "$OUT"
total=0
for f in capitulos/[0-9][0-9]-*.md; do
  prosa=$(awk 'NR==1 && /^---$/ {fm=1; next} fm && /^---$/ {fm=0; next} fm {next} /<!-- BIT/ {exit} {print}' "$f")
  n=$(printf '%s\n' "$prosa" | wc -w | tr -d ' ')
  total=$((total + n))
  printf '%s\t%s\n' "$(basename "$f" .md)" "$n"
  printf '%s\n\n' "$prosa" >> "$OUT"
done
printf 'TOTAL\t%s\n' "$total"
