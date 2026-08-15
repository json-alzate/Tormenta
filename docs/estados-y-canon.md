# Estados y canon

## Qué es canon

**Canon = lo que está en `main` y no tiene marca de duda.** Si algo es canon, cualquier
capítulo puede apoyarse en ello sin preguntar. Si no es canon, no se puede sembrar un
indicio sobre eso.

Esa es toda la utilidad del sistema: **saber sobre qué se puede construir.**

## El `estado:` de cada archivo

Todo archivo de `biblia/` y de `libros/` lleva un `estado` al principio, en frontmatter:

```yaml
---
estado: propuesta | en-revision | canon | congelado
revisado: 2026-08-14
---
```

| Estado | Qué significa | ¿Se puede construir encima? |
|---|---|---|
| `propuesta` | lo escribí yo (o tú) para tener de dónde agarrarse. Nadie lo ha confirmado | **No.** Se puede usar para pensar, no para sembrar |
| `en-revision` | está en un PR abierto, se está evaluando | No todavía |
| `canon` | decidido. Cambiarlo implica revisar lo que dependa de ello | **Sí** |
| `congelado` | canon y además **sembrado en el manuscrito**. Cambiarlo obliga a reescribir páginas | Sí, y con confianza |

Ahora mismo **toda la biblia es `propuesta`**, salvo lo que tú confirmes. Eso es correcto
y es el punto de partida: son andamios para que tengas de dónde agarrarte, no decisiones
tomadas por mí.

`congelado` aparece cuando empiece el manuscrito. Es el estado que evita el peor problema
de las sagas largas: cambiar un dato en el libro 4 que ya estaba escrito en el libro 1.

## Marcas dentro del texto

| Marca | Significado |
|---|---|
| ⚠️ | dato provisional dentro de un archivo que por lo demás es canon |
| **negrita en una pregunta** | decisión pendiente; debería tener entrada en `13-decisiones-abiertas.md` |
| `<!-- comentario -->` | nota de trabajo que no forma parte del contenido |

## Cómo asciende algo a canon

1. Sale de una sesión, de un PR de `mundo/`, o de escribir un capítulo y descubrirlo.
2. Se escribe **en su archivo de la biblia** (no en el taller, no en las notas).
3. Se le pone `estado: canon` y la fecha en `revisado:`.
4. Se tacha la pregunta correspondiente en `biblia/13-decisiones-abiertas.md` y se mueve a
   la sección *Respondidas*, con la fecha.
5. Se añade al glosario si trae términos o nombres nuevos.
6. Merge a `main`.

Los pasos 4 y 5 son los que se olvidan siempre y los que mantienen el proyecto navegable
dentro de un año.

## Cómo se degrada algo (porque va a pasar)

Si al escribir un capítulo descubres que una decisión canon no funciona:

1. Rama `mundo/…` y PR aparte. **Nunca se cambia el canon dentro de un PR de escritura**:
   se mezclan dos discusiones y se decide mal.
2. En el PR se listan las dependencias: qué archivos y qué capítulos se apoyaban en eso.
3. Lo viejo va a `notas/descartes.md` con el motivo.

Escribir descubre cosas que la planificación no puede descubrir. Que el canon cambie no es
un fallo del sistema; el sistema existe precisamente para que cambiarlo no rompa nada.

## Lo que nunca se toca sin una discusión aparte

- La regla innegociable de `biblia/06-la-deuda-y-el-siglo-xx.md`.
- Las reglas y costes de `biblia/08-reglas-y-costes.md` una vez sembrados en el manuscrito.
- El final de la saga, cuando exista.
