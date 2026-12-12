#!/usr/bin/env bash
# Auditoría mecánica de un relato. Uso: auditar.sh archivo.md
# No juzga la calidad: solo caza lo que se puede contar.
f="$1"
[ -f "$f" ] || { echo "no existe $f"; exit 1; }

echo "== $f"
echo "palabras: $(wc -w < "$f")"
echo "capítulos: $(grep -c '^## ' "$f")"

echo "-- palabras prohibidas (deben ser 0) --"
grep -n -i -E '\b(pensantes?|ajedrez|jaque|peón|peones|tablero|tablas|mate|magia|mágic[oa]s?|hechic[a-z]+|conjuro|portal|dimensi[oó]n|demonios?|chaturanga|arrendajos?)\b' "$f" | sed 's/^/  /'

echo "-- vocabulario de partida como metáfora (revisar a mano) --"
grep -n -i -E '\b(jugada|partida|pieza|piezas|duelo|casilla|ficha)\b' "$f" | sed 's/^/  /'

echo "-- comillas de diálogo (deben ser 0) --"
grep -n -E '[«»“”"]' "$f" | sed 's/^/  /' | head -20

echo "-- cursivas (máx. 3 pensamientos breves) --"
echo "  $(grep -o -E '(^|[^*])\*[^*]+\*([^*]|$)' "$f" | wc -l) cursivas"

echo "-- tics (conteos) --"
for p in 'como si' 'no era [^,.]* sino' 'no fue [^,.]* sino' 'algo en su interior' 'una mezcla de' 'no pudo evitar' 'sintió que' 'escalofrío' 'de repente' 'susurr' 'el silencio se hizo' 'el tiempo pareció' 'no llegó a los ojos' 'luz dorada' 'tierra mojada' 'muchos años después' 'por un instante' 'como quien' 'como una? '; do
  n=$(grep -o -i -E "$p" "$f" | wc -l)
  [ "$n" -gt 0 ] && echo "  [$n] $p"
done

echo "-- rayas de inciso en narración (—texto— sin diálogo) --"
echo "  $(grep -v '^—' "$f" | grep -c -E '—[^—]+—')"

echo "-- «con su permiso» y variantes --"
grep -n -i -E 'con su permiso|si usted me concede|me permite|si se me autoriza' "$f" | sed 's/^/  /' | head -12

echo "-- regreso tras --- --"
awk '/^---$/{f=1} f' "$f" | head -20
