#!/usr/bin/env bash
# lint-canon.sh — el guard del canon.
#
#   1. Palabras prohibidas en el MANUSCRITO (no en la biblia: ahí sí se pueden nombrar).
#   2. Archivos de src/ sin `estado:` en el frontmatter.
#   3. Enlaces internos rotos.
#
# Uso:  ./tools/lint-canon.sh          Sale con código 1 si algo falla.

set -uo pipefail
cd "$(dirname "$0")/.." || exit 1

fallos=0
rojo()  { printf '\033[31m  ✗ %s\033[0m\n' "$1"; }
gris()  { printf '\033[90m    %s\033[0m\n' "$1"; }

# Ver src/shared/glosario.md, sección "Palabras prohibidas en el texto".
PROHIBIDAS='ajedrez|jaque|tablero|peón|hechicer|hechizo|conjuro|dimensión|portal|plano astral'

echo "1. Palabras prohibidas en el manuscrito"
capitulos=$(find src/libros -path '*/capitulos/*.md' 2>/dev/null)
if [ -z "$capitulos" ]; then
  gris "(aún no hay capítulos escritos)"
else
  hits=$(echo "$capitulos" | tr '\n' '\0' | xargs -0 grep -Ein "$PROHIBIDAS" 2>/dev/null)
  if [ -n "$hits" ]; then
    echo "$hits" | while IFS= read -r l; do rojo "$l"; done
    fallos=1
  else
    gris "limpio"
  fi
fi

echo "2. Frontmatter 'estado:' en src/"
sin_estado=$(find src/core src/shared src/libros -name '*.md' 2>/dev/null \
  | while IFS= read -r f; do
      sed -n '1,5p' "$f" | grep -q '^estado:' || echo "$f"
    done)
if [ -n "$sin_estado" ]; then
  echo "$sin_estado" | while IFS= read -r f; do rojo "sin estado: $f"; done
  fallos=1
else
  gris "todos declaran su estado"
fi

echo "3. Enlaces internos"
rotos=$(find . -name '*.md' -not -path './.git/*' -print0 \
  | xargs -0 grep -oEn '\]\([^)#:]+\.md[^)]*\)' 2>/dev/null \
  | sed 's/)$//' \
  | while IFS=: read -r archivo _ enlace; do
      destino=$(echo "$enlace" | sed 's/.*(//; s/#.*//')
      base=$(dirname "$archivo")
      [ -f "$base/$destino" ] || echo "$archivo → $destino"
    done)
if [ -n "$rotos" ]; then
  echo "$rotos" | while IFS= read -r l; do rojo "$l"; done
  fallos=1
else
  gris "todos resuelven"
fi

echo
if [ "$fallos" -eq 0 ]; then
  printf '\033[32m✓ canon limpio\033[0m\n'
else
  printf '\033[31m✗ hay que arreglar lo de arriba\033[0m\n'
fi
exit "$fallos"
