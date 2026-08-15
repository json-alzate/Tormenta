#!/usr/bin/env bash
# contar-palabras.sh — cuánto manuscrito hay, por capítulo y por libro.
# El objetivo por capítulo es 2.500-4.500 palabras (ver src/core/estilo.md).
#
# Uso:  ./tools/contar-palabras.sh

set -uo pipefail
cd "$(dirname "$0")/.." || exit 1

total_saga=0
for libro in src/libros/*/; do
  [ -d "$libro/capitulos" ] || continue
  nombre=$(basename "$libro")
  caps=$(find "$libro/capitulos" -name '*.md' | sort)
  [ -z "$caps" ] && { printf '\033[90m%s — sin capítulos todavía\033[0m\n' "$nombre"; continue; }

  printf '\033[1m%s\033[0m\n' "$nombre"
  total_libro=0
  while IFS= read -r cap; do
    # Se descuenta el frontmatter y los comentarios HTML de trabajo.
    n=$(sed '1{/^---$/,/^---$/d;}' "$cap" | sed 's/<!--.*-->//' | wc -w | tr -d ' ')
    total_libro=$((total_libro + n))
    aviso=""
    [ "$n" -lt 2500 ] && aviso=" ← corto"
    [ "$n" -gt 4500 ] && aviso=" ← largo"
    printf '  %-45s %6s%s\n' "$(basename "$cap")" "$n" "$aviso"
  done <<< "$caps"

  printf '  %-45s \033[1m%6s\033[0m  (objetivo 100.000-140.000)\n\n' "TOTAL" "$total_libro"
  total_saga=$((total_saga + total_libro))
done

printf 'Saga completa: \033[1m%s\033[0m palabras\n' "$total_saga"
