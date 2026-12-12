# Informe de la mañana — noche del 2026-10-23 al 24

> **Provisional**, escrito por el relevo 1 de la noche (empezó a las 21:00) y ampliado por el relevo 3 (01:13) por el relevo 5 (03:33; añade también lo del relevo 4) , por el relevo 6 (04:30) , por el relevo 7 (05:02) y por el relevo 8 (05:31). Si un relevo trabaja después,
> que lo rehaga o añada su tramo al final. El informe de la noche anterior está en
> `informes/informe-manana-2026-10-23.md`. Las cifras de palabras se midieron con `wc -w` sobre la prosa, sin
> front-matter ni bitácoras (`sh _trabajo/compilar.sh` para el libro). Las horas salen de `date`.

## En una línea

**El libro 1 está declarado «VERSIÓN FINAL RECONTRAREVISADA: sí»** desde las 21:16: prólogo + 34 capítulos,
**121.692 palabras de prosa**. Con esa puerta abierta se escribieron los primeros **4 relatos nocturnos**, cada uno
con dos revisiones de revisores distintos: «El oído malo» (5.107 palabras, notas 8 → 9), «El de verdad» (5.129, 8 → 8),
«Toque en seco» (4.752, 8 → 9) y «Sin barco» (4.688, 7 → 8). Total: **19.676 palabras**. El relevo 3 (23:30–01:13) añadió
**6 relatos más**, con el mismo ciclo: «Lo que cuaja» (4.596, 8 → 8), «Fiado» (5.278, 8 → 9), «La cítola» (4.813, 8 → 9),
«La contesta» (4.938, 7 → 8), «Con una seca de atraso» (4.631, 8 → 9) y «El martillo de oír» (5.176, 7 → 8): **29.432 palabras**.
El relevo 4 (01:30) hizo el **epub del libro** (frente H). El relevo 5 (02:30–03:33) escribió los dos últimos, uno por
Silla que faltaba: «Mientras el río corra» (el Sur, 4.953, 8 → 9) y «Un palmo debajo del agua» (los Vados, 4.853, 8 → 8):
**9.806 palabras**. El relevo 6 (04:00–04:30) escribió el 13, el primero fuera de las Sillas: «Del fondo de la olla» (una venta de arrieros en el puerto entre el Páramo y Sal, 4.562, 8 → 8). La serie: **13 relatos, 63.442 palabras** (medidas a las 04:29 con `wc -w`, sin front-matter ni título; a las 03:32 los 12 daban 58.870).

## Horas, cortes y decisiones

- **Arranque:** el relevo 1 pasó los filtros a las 21:00:19. `.inicio_epoch_noche` es el del 22 (21:26). No se
  renovó, y el protocolo no pide que se renueve.
- **Tramos:** relevo 1, 21:00–22:07; relevo 2, 22:30 (arrancó y no dejó nada: ni archivos ni entradas, y su lock no se refrescó después de las 22:31; probablemente su turno murió con subagentes vivos); relevo 3, 23:30–01:13; relevo 4, 01:30–~01:42 (dejó el epub, pero no el relato 11 que había lanzado: su lock no se refrescó después de ~01:34, otra vez un turno muerto con un subagente vivo); relevo 5, 02:30–03:33; relevo 6, 04:00–04:30; relevo 7, 05:00–05:02 (solo comprobación). **Total trabajado: ~4 h 42 min.**
- **Cortes por cuota:** ninguno.
- **Subagentes:** nunca más de 2 a la vez, y ninguno quedó vivo al cerrar el turno.
- **Decisiones que el autor debería conocer:**
  1. **Se declaró la versión final (frente I).** Una tercera lectura, solo de comprobación, revisó los 16
     capítulos tocados por los últimos arreglos (informes 17 y 17b) y dijo «lista» con 6 arreglos de una frase,
     que están aplicados. Siguen abiertas 5 decisiones que son del autor y no bloquean (abajo).
  2. **Cap. 33:** «la Pólder de los números» pasa a **«Judit Pólder»**: la expresión apuntaba a Susana, la de
     las cuentas.
  3. **Cap. 01:** «el reloj de la torre de la casa Grieta» (antes «de su casa»; el sujeto era el hermano de la Orden).
  4. **Relatos nocturnos: sin ciudades con nombre del libro.** Se aplica el mismo criterio que a los
     personajes. Fuera Hollín, Las Pailas y Puerto Candela, y entran sitios inventados (vado de las Corocoras,
     Salobral, Cuajadero). Las Sillas sí se nombran.
  5. **Relatos 05–10 (relevo 3):** el mismo criterio con los nombres. Se cambiaron los que chocaban con el libro o
     entre relatos: Gumercinda → Clodomira (por la Gumersinda del 04), Sixta → Celsa, Remigio → Filemón (por la Nana
     Remigia del cap. 01), Pancracio → el Atanasio, Pozo Ancho → La Querencia (para no rozar Pozoseco).
  7. **Epub sin autor ni portada** (relevo 4): `_trabajo/epub.py` → `_trabajo/libro-1-nubes-negras.epub`. Sin `dc:creator`
     porque no consta el nombre con que firmar, y con portada de texto. No hay `epubcheck` en la máquina: no está
     validado contra la norma.
  8. **Los relatos 11 y 12 cambian de eje** (relevo 5): un pleito de compadres con humor seco (11) y un oficio, el
     desmonte de una casa sobre pilotes (12). Ninguno tiene sonidos que se guardan. En el 12, la niebla de los Vados
     se queda en tiempo normal, sin inclinarla hacia «viva» ni «la de abajo». La segunda revisión le dio 9 en eso.
  9. **Grep de prohibidas en plural:** el relato 11 traía «peones», y el `grep -w` con «peón» no lo cazaba. Lo cazó
     la revisión. Se repasaron con plurales los 35 capítulos y los 12 relatos: 0.
  10. **Relato 13, fuera de las Sillas** (relevo 6). El eje es la costumbre del plato puesto para el viajero, de `la-concordia.md`. La revisión 1 cazó un choque con **la Tapa**: había «ni una nube» y un patio «azul», y el cielo está siempre cubierto. También sobraba una muda, que habría puesto el relato después de la Noche. Las dos cosas están arregladas. **No se empezó el 14**: no había un eje sin gastar en un sitio que no pisara el libro.
  6. **La serie de nocturnos empieza a repetir fondo.** Cinco de los diez (05, 06, 08, 09, 10) giran en torno a un
     sonido o una palabra que se guarda y se suelta después, o a una voz que se separa de quien la dijo. Los
     revisores lo marcaron en cada uno. Queda anotado en `nocturnos/README.md` como fondo agotado, con avisos de
     orden de lectura. Si el autor los quiere juntar en un volumen, conviene intercalarlos o descartar alguno.

## Frentes

| # | Qué se hizo esta noche | Estado |
|---|---|---|
| A | Nada: ya estaba ✅ y ningún informe nuevo pedía cambios de escaleta | ✅ |
| B | Nada que escribir: 34/34. Se movieron 6 frases (frente D) | ✅ |
| C | Tercera lectura (comprobación) de 01, 03, 06, 12, 15 \| 18, 20, 22, 23, 24, 27, 29, 31, 32, 33, 34: `informes/17-comprobacion-00-16.md` («lista con 2 arreglos»), `17b-comprobacion-17-34.md` («lista con 4»). Prohibidas: 0 | ✅ |
| D | Los 6 arreglos de 17/17b, en 01, 06, 27, 29, 32 y 33, con una línea en la bitácora de cada capítulo. Libro: 121.702 → **121.692** | ✅ |
| E | `assets/mapas/terrahonda-sillas.svg`: añadida la ensenada de los Alcatraces (c7). XML válido, revisado en render | ◐ falta la Ciénaga, que no tiene sitio fijado |
| F | `docs/decisiones-abiertas.md`: las 7 decisiones de la noche anterior que faltaban, y el bloque nuevo «Pendientes para el autor» | ◐ |
| G | `reparto-menor.md`, `oton-grieta.md` y `nestor-duarte.md` alineados con los arreglos 14c–16d. **Néstor muere en la crecida 8, no en la 7** (la ficha se contradecía) | ◐ |
| H | La comprobación (C) era el paso que faltaba para cerrar la ronda de pulido. **Relevo 4: epub** (`_trabajo/epub.py`, solo biblioteca estándar) → `_trabajo/libro-1-nubes-negras.epub`, 277 KB, prólogo + 34 capítulos en cuatro partes, 121.692 palabras (texto idéntico a `compilar.sh`); los 44 XML pasan `xmllint` | ◐ faltan autor en metadatos, portada y `epubcheck` |
| I | **Declarada** a las 21:16 (línea en `estado.md`) | ✅ |
| J | `src/relatos/nocturnos/`: relevo 1: 01 «El oído malo» (5.107; revisiones 8 → 9), 02 «El de verdad» (5.129; 8 → 8), 03 «Toque en seco» (4.752; 8 → 9), 04 «Sin barco» (4.688; 7 → 8). Relevo 3: 05 «Lo que cuaja» (4.596; 8 → 8), 06 «Fiado» (5.278; 8 → 9), 07 «La cítola» (4.813; 8 → 9), 08 «La contesta» (4.938; 7 → 8), 09 «Con una seca de atraso» (4.631; 8 → 9), 10 «El martillo de oír» (5.176; 7 → 8). Relevo 5: 11 «Mientras el río corra» (4.953; 8 → 9), 12 «Un palmo debajo del agua» (4.853; 8 → 8). Los 12 con `estado: revisado`, **58.870 palabras (medidas ahora con `wc -w`; la suma de las cifras de cada relevo da 58.914)**. Índice, recursos gastados y avisos de lectura en `nocturnos/README.md`; revisiones y registros en `nocturnos/_revisiones/` | ✅ 13 hechos: uno por Silla y el 13 en una venta de la raya. Relevo 6: 13 «Del fondo de la olla» (4.562; 8 → 8). **63.442 palabras** a las 04:29 |

## Lo que el autor tiene que leer o decidir

Está en `docs/decisiones-abiertas.md`, bloque «Pendientes para el autor»:

- **«Me la cobras después»** (28, 29): se dejó como amenaza. Si no era la intención: «Me la pagas después».
- **«la Vela» / «vela»** se confunden; arreglarlo pediría cambiar la unidad de la noche en todo el libro.
- **Dónde está la Ciénaga** (cap. 18).
- **La segunda vez que Néstor pasa por la puerta de su padre** (25) no se cuenta.
- **Los «once años» de la lectora** (12, 15), que se redondean a propósito.

## Cierre del relevo 1 (22:07)

- 20 subagentes, nunca más de 2 a la vez, todos entregaron. Ningún corte de cuota.
- Todas las cifras de este informe se midieron con `wc -w` a la hora del cierre.
- **Para quien siga:** el libro no tiene trabajo pendiente que no dependa del autor. J puede seguir con otro par de
  relatos si queda tiempo para el ciclo completo antes de las 06:30.

## Cierre del relevo 3 (01:13)

- Pasó los filtros a las 23:30 (lock del relevo 2 caducado). Trabajó solo en J: 6 relatos, cada uno con su ciclo
  completo (borrador → revisión 1 → reescritura → revisión 2 → arreglos de una frase, aplicados con reemplazo exacto).
- 24 subagentes, en pares que terminaban antes del siguiente paso; nunca más de 2 vivos y ninguno quedó vivo al cerrar.
  Ningún corte de cuota.
- Cifras medidas con `wc -w` sobre la prosa, sin front-matter, a la hora del cierre. Prohibidas 0 en los 6
  (`grep -w`, incluidos Dios/santo/iglesia/misa); «como si» 0–1 por relato.
- Tres relatos necesitaron «reescribir en parte» en la primera revisión (08, 09, 10: gancho 7) y otro (07) tenía el
  gancho en 7. Los cuatro pasaron la segunda revisión con 8 o 9.
- A–I sin tocar: el relevo 1 ya los movió esta noche, y lo pendiente depende del autor.

## Cierre del relevo 5 (03:33)

- Pasó los filtros a las 02:30:15 (lock del relevo 4, de hacía 3.341 s, caducado). Trabajó solo en J y retomó el
  relato 11 que el relevo 4 no llegó a entregar.
- Al recontar las Sillas salió que **los Vados** tampoco tenía relato: el README daba el Sur como la última. Son doce:
  las ocho de `las-ocho-sillas.md` y las cuatro mayores de `terrahonda.md`. De ahí salió el 12.
- 8 subagentes, **uno a la vez y en primer plano**: se esperó cada entrega antes de seguir, para no repetir lo del
  relevo 2 y el 4. Ninguno queda vivo. Sin cortes de cuota.
- Los dos ciclos completos fueron borrador → revisión 1 → reescritura → revisión 2 (en frío, antes de leer la 1) →
  arreglos de una frase, que apliqué yo con reemplazo exacto. Cifras medidas con `wc -w` sobre la prosa, sin
  front-matter. Prohibidas 0 con plurales. «como si»: 0 en los dos.
- **Para quien siga:** el libro no tiene trabajo pendiente que no dependa del autor, y la serie de nocturnos tiene un
  relato por Silla. Un relato 13 solo vale con un eje que no esté en la lista de gastados de `nocturnos/README.md`
  y en un sitio que no sea Silla (camino, frontera, alta mar). Si no hay esa idea, mejor no gastar cuota.

## Cierre del relevo 6 (04:30)

- Pasó los filtros a las 04:00:14. No había lock, porque el relevo 5 lo borró. Trabajó solo en J.
- El relato 13, «Del fondo de la olla» (`nocturnos/13-del-fondo-de-la-olla.md`), pasó el ciclo completo: borrador →
  revisión 1 (8, coherencia 6) → reescritura → revisión 2 en frío (8, coherencia 8) → 5 arreglos de una frase, que
  apliqué yo con reemplazo exacto. Mide **4.562 palabras**. Prohibidas 0 con plurales, palabras de cielo
  (azul, nube, estrella, sol) 0 y «como si» 1.
- 4 subagentes, uno a la vez y en primer plano. Ninguno queda vivo. Sin cortes de cuota.
- **No se empezó el 14.** Sigo lo que aconsejó el relevo 5: sin un eje sin gastar y un sitio que no pise el libro,
  no se gasta cuota. El razonamiento está en la bitácora (04:30).
- **Para quien siga:** lo mismo que dejó dicho el relevo 5, y ahora con 13 relatos. Si llega un relevo antes de las
  06:30, lo único que queda es releer y retocar este informe.

## Cierre del relevo 7 (05:02)

- Pasó los filtros a las 05:00:14. No había lock. **J no se tocó**: entre las 05:00:14 y las 06:30 quedan 89 min 46 s, y el
  protocolo (§5.2) pide al menos 90.
- Comprobación mecánica del estado final, medida a las 05:01: el libro, con `compilar.sh`, tiene **121.692 palabras de prosa**
  y no ha cambiado. Los nocturnos son **13 relatos, 63.442 palabras** (sin front-matter ni título). Prohibidas con plurales
  en el manuscrito compilado y en los 13 relatos: **0**.
- No lancé subagentes y no hubo cortes de cuota. **Total trabajado esta noche: ~4 h 42 min.**

## Cierre del relevo 8 (05:31)

- Pasó los filtros a las 05:30:17. **J no se tocó** (60 min hasta las 06:30; §5.2 pide 90). A–I sin trabajo que no dependa del autor.
- Comprobado: ningún capítulo ni relato cambió desde las 05:02; `compilar.sh` sigue en **121.692 palabras de prosa**.
- Sin subagentes, sin cortes de cuota. El total de la noche no cambia (~4 h 45 min contando este tramo).

## Cierre del relevo 9 (06:01), último de la noche

- Pasó los filtros a las 06:00:14. **J no se tocó** (30 min hasta las 06:30; §5.2 pide 90). A–I sin trabajo que no dependa del autor.
- Comprobado: ningún capítulo ni relato cambió desde las 05:31; `compilar.sh` sigue en **121.692 palabras de prosa**.
- Sin subagentes, sin cortes de cuota. El total de la noche no cambia (~4 h 45 min).
