# Arquitectura del repo

Estructura de proyecto Angular aplicada a una novela. La idea: **saber sin pensar dónde
va cada cosa y dónde encontrarla**, y que el árbol te diga de qué depende qué.

## El mapeo

| Angular | Aquí | Por qué |
|---|---|---|
| `src/` | `src/` | lo que **es** la obra. Todo lo demás es proceso |
| `core/` | `src/core/` | se carga una vez y condiciona todo. Premisa, reglas, voces, estilo |
| `shared/` | `src/shared/` | **la biblia**: el catálogo que se consulta desde cualquier capítulo |
| `features/` (lazy) | `src/libros/` | no necesitas el libro 4 cargado para escribir el 1 |
| `models/` | `src/models/` | la *forma* de un capítulo o una ficha. Literalmente una interface |
| `app.routes.ts` | `escaleta.md` | qué POV se monta en qué capítulo y en qué orden |
| `assets/` | `assets/` | mapas, genealogías, referencias visuales |
| `utils/` | `tools/` | scripts. `lint-canon.sh` es el guard |
| `environments/` | — | no existe como carpeta: son las **ramas** + el `estado:` del frontmatter |

**Las rutas no son la geografía.** Una ruta dice qué se monta y en qué orden; eso aquí es
la escaleta. La geografía son datos del mundo y vive en `src/shared/geografia/`. El orden
de lectura y el mapa son dos cosas que conviene no mezclar nunca en una saga.

## core/ contra shared/ — la regla que los separa

Si no es tajante, la carpeta es decoración. Aquí lo es:

| | `core/` | `shared/` |
|---|---|---|
| Qué es | contratos, invariantes | catálogo consultable |
| Cambia | casi nunca | cada semana |
| Si cambias algo | revisas la novela entera | no rompes nada |
| Ejemplo | «la magia no explica el mal, lo cobra» | una ficha de personaje nueva |

Ante la duda: **¿si cambio esto, tengo que releer capítulos ya escritos?** Sí → `core/`.
No → `shared/`.

## Dónde va cada cosa

| Si estás escribiendo… | Va en |
|---|---|
| una regla de cómo funciona la magia | `src/core/reglas-y-costes.md` |
| en qué persona narra un personaje nuevo | `src/core/voces-y-pov.md` |
| una ficha de personaje | `src/shared/personajes/` (con `src/models/personaje.md`) |
| una ciudad, un río, un reino | `src/shared/geografia/` |
| algo de la Cornisa o de la Niebla | `src/shared/mundos/` |
| una orden, una compañía, un gremio | `src/shared/facciones/` |
| las brujas, el Pacto, la Deuda | `src/shared/magia/` |
| una fecha | `src/shared/cronologia.md` |
| un término o nombre propio nuevo | `src/shared/glosario.md` **siempre, el mismo día** |
| un capítulo | `src/libros/<libro>/capitulos/NN-personaje.md` |
| el orden de los capítulos | `src/libros/<libro>/escaleta.md` |
| una pregunta sin responder | `docs/decisiones-abiertas.md` |
| una idea suelta que no sabes dónde va | `notas/ideas.md` |
| algo que descartaste | `notas/descartes.md`, **con el motivo** |

## Convenciones

- **Sin numeración en los nombres**, salvo en `capitulos/`, donde el orden *es* el
  contenido. En el resto, la carpeta ya da el contexto y el número estorba al renombrar.
- Nombres en minúsculas, con guiones, sin tildes: `los-cuatro-reyes.md`.
- Todo archivo de `src/` abre con frontmatter:
  ```yaml
  ---
  estado: propuesta | en-revision | canon | congelado
  revisado: 2026-08-14
  ---
  ```
- Referencias entre archivos: ruta desde la raíz del repo, en backticks
  (`src/shared/glosario.md`). Los enlaces clicables solo en los índices.

## Cuándo se parte un documento

Hoy `src/shared/mundos/la-cornisa-y-los-aleros.md` mezcla un lugar, un pueblo y un poder
mágico, y está bien así: son treinta líneas fuertemente entrelazadas y partirlas ahora
sería reescribir, no ordenar.

**Se parte cuando pase de ~200 líneas o cuando dos de sus partes empiecen a citarse por
separado desde otros archivos.** Entonces: la criatura a `shared/criaturas/`, el lugar a
`shared/geografia/`, el poder a `shared/magia/`. Lo mismo pasó con `facciones/`: se creó (2026-10-23) cuando la Orden de la Mesa Puesta
pidió ficha propia en vez de un párrafo dentro de `geografia/terrahonda.md`.

Es la misma regla que con los módulos: no se extrae hasta que el peso lo justifique.

## tools/

| Script | Qué hace |
|---|---|
| `lint-canon.sh` | palabras prohibidas en el **manuscrito** (no en la biblia, ahí sí se nombran), archivos de `src/` sin `estado:`, enlaces internos rotos |
| `contar-palabras.sh` | palabras por capítulo y por libro, avisando de los que se salen del objetivo |

Se pueden colgar de un `pre-commit`, pero mejor cuando haya manuscrito de verdad: hasta
entonces solo estorba.

## Lo que deliberadamente NO se copió de Angular

- **`environments/`** — ya está resuelto mejor con ramas y con el `estado:` del
  frontmatter. Una carpeta más sería duplicar el concepto.
- **`guards/`, `pipes/`, `directives/`** — no tienen equivalente honesto. Serían carpetas
  vacías con nombre bonito.
- **`app.module`** — el `README.md` de cada carpeta hace ese trabajo.
