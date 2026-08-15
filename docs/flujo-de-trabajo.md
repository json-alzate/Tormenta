# Flujo de trabajo

Un GitHub flow adaptado a escribir una novela. La idea es que **el canon nunca esté a
medio decidir**: todo lo que está en discusión vive fuera de `main` hasta que se cierre.

## Los tres ambientes

| Ambiente | Equivale a | Dónde vive | Qué es |
|---|---|---|---|
| 🔥 **Cocina** | desarrollo local | rama `sesion/…`, `escritura/…`, `mundo/…` | Todo vale. Se escriben barbaridades, se contradice la biblia, se prueban tres nombres. Nadie juzga nada aquí |
| 👀 **Revisión** | staging | **Pull Request abierto** | Lo que ya tiene forma y se está evaluando. Se lee en frío, se discute, se itera. Puede morir aquí |
| 📕 **Canon** | producción | rama `main` | La verdad del mundo. Sin contradicciones, sin dudas anotadas al margen |
| 🗑️ **Descartado** | — | `notas/descartes.md` + PR cerrado sin merge | Lo que se probó y no fue. **Con el motivo escrito** |

La regla que hace que esto funcione: **nada llega a `main` el mismo día que se escribió.**
Un PR pasa por lo menos una noche abierto. Lo que parece brillante a las 11 de la noche
casi nunca lo es a las 8 de la mañana, y ese es el único filtro de calidad que de verdad
funciona escribiendo.

## Ramas

```
main                          📕 canon
 ├── sesion/01-los-deseos      🔥 una sesión de decisiones
 ├── escritura/L1-c01-vantre   🔥 un capítulo
 ├── mundo/nombres-reinos      🔥 un cambio suelto de biblia
 └── arreglo/typo-glosario     🔥 corrección menor (puede ir directo a main)
```

| Prefijo | Para qué | Ejemplo |
|---|---|---|
| `sesion/` | una sesión de taller con ejercicios | `sesion/01-los-deseos` |
| `escritura/` | un capítulo de manuscrito | `escritura/L1-c01-vantre` |
| `mundo/` | un cambio de biblia que no viene de una sesión | `mundo/religion-orden` |
| `arreglo/` | erratas, formato, enlaces rotos | `arreglo/glosario-tildes` |

## El ciclo completo

```
1. git switch -c sesion/01-los-deseos     → abres la cocina
2. rellenas taller.md, sin filtro          → 🔥
3. commit + push                           → 🔥
4. abres el PR                             → 👀 empieza la revisión
5. lo discutimos aquí, iteras en la rama   → 👀 (esto puede dar varias vueltas)
6. escribes cierre.md: qué quedó y qué no  → 👀
7. llevas lo aprobado a biblia/ y tachas
   lo respondido en 13-decisiones-abiertas → 👀 último commit del PR
8. merge a main                            → 📕 ya es canon
9. lo descartado, a notas/descartes.md     → 🗑️
```

Los pasos 7 y 8 son los importantes: **un PR no se mergea porque la conversación terminó,
sino cuando la decisión ya está escrita en la biblia.** Si se mergea el taller sin
trasladarlo, en tres meses la decisión existe pero nadie la encuentra.

## Commits

Formato `ámbito: qué`. Ámbitos: `sesion`, `biblia`, `cap`, `docs`, `notas`, `arreglo`.

```
sesion(01): ejercicios 1 y 2, la humillacion fundacional
biblia(reyes): el deseo de Vantre y Duarte pasan a canon
cap(L1-01): primer borrador del capitulo de Vantre
docs: flujo de trabajo y ambientes
arreglo: enlaces rotos en el glosario
```

**Un commit = una decisión cerrada o un bloque de trabajo terminado**, no un guardado por
tiempo. En este proyecto el historial de git es la bitácora de cómo se fue aterrizando la
idea, y eso vale tanto como los archivos.

Sin tildes en los mensajes de commit (evita problemas de codificación en algunas
terminales). En el contenido de los archivos sí, siempre.

## Etiquetas sugeridas para los PRs

`sesion` · `mundo` · `manuscrito` · `en-frio` (esperando la noche de reposo) ·
`bloqueado` (depende de otra decisión) · `descartar`

## Comandos que vas a usar el 95% del tiempo

```bash
git switch main && git pull            # ponerte al día
git switch -c sesion/02-el-final       # abrir cocina
git add -A && git commit -m "sesion(02): ejercicio 1"
git push -u origin sesion/02-el-final  # y abrir el PR desde el enlace que imprime
git switch main && git pull            # después del merge
```
