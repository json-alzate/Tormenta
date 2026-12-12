# Protocolo de la noche — cómo trabaja un agente que arranca desde cero

> Lo ejecuta cada agente que lanza el schedule de Paseo («Tormenta: noche de trabajo»), cada
> 30 min entre las 21:00 y las 06:59 (America/Bogota). Cada agente empieza sin memoria: todo
> lo que necesita está en archivos. Contexto del encargo: `estado.md`.

## 0. Antes de leer nada más (comando, no lectura)

Desde `/Users/jheisonalzate/Documents/Tormenta`:

```bash
T=src/libros/libro-01-nubes-negras/_trabajo
[ -f $T/PARAR ] && echo "PARAR" ; \
[ -f $T/.lock ] && echo "lock hace $(( $(date +%s) - $(cat $T/.lock) )) s" ; \
date '+%F %T'
```

- Existe `PARAR` → termina con una línea: «detenido por PARAR». No hagas nada más.
- El lock tiene **menos de 2.100 s (35 min)** → hay otro agente vivo. Termina con una línea:
  «otro agente activo». No leas ni escribas nada más (ahorra cuota).
- No hay `.inicio_epoch_noche` → el autor no ha dado la orden de arrancar. Termina: «sin orden».
- Hora Bogotá entre 06:30 y 20:59 → termina: «fuera de la ventana nocturna».
- Si pasas todos los filtros: `date +%s > $T/.lock` y sigue. **Refresca el lock** después de
  cada unidad de trabajo (cada capítulo, cada auditoría, cada ≤10 min).

Al terminar tu turno (por haber agotado el trabajo de la ventana, o por la hora): borra el lock.

## 1. Orientación (máx. 5 min)

1. Lee `estado.md` (inventario, frentes, bitácora) y este protocolo.
2. Lee `informes/` solo si vas a tocar un frente que dependa de ellos.
3. Elige el frente (ver §2), anota en la bitácora: hora + frente + qué vas a hacer.

## 2. Qué frente toca

Cada noche **todos** los frentes A–I deben avanzar algo verificable. Orden de prioridad:

1. **A** primero (aplicar informes de diseño a escaleta/datos-fijos) si está ☐: sin eso, los
   capítulos nuevos nacen contradictorios.
2. Luego rota: mira la bitácora y toma el frente **que más tiempo lleva sin tocarse** entre
   B, C, E, F, G, D. El frente B (borradores) se lleva el 50 % del tiempo total, pero ningún
   otro puede quedar en cero al amanecer.
3. **H e I** solo cuando B esté completo (34 de 34) y C/D hayan pasado al menos una vez.
4. **J** solo si I está ✅ (ver §5).

**Motivo del cielo (decisión del autor, 2026-10-22):** sección «El cielo que se carga» en
`motivos.md`. Aplica a todo capítulo nuevo y a los 13 ya escritos (que casi no lo tienen).
- Frente A: añadir a `escaleta.md` una columna «cielo» con una **posibilidad** por capítulo
  (o «—» si la escena transcurre bajo techo y no cabe), según el arco por partes.
- Frente B: el toque se escribe solo donde la escena ya lo pide. Sin metáfora explícita.
  Un capítulo sin cielo es válido.
- Frente D: en los 13 ya escritos, añadir el toque solo en los pasajes donde encaje de verdad
  (escenas al aire libre, esperas, el cuerpo); ediciones mínimas. Si no hay dónde, no se toca.
- Frente C: toda auditoría de estilo puntúa este motivo y caza lo forzado, lo mal ubicado y lo
  explícito («se avecinaba una tormenta», etc.) igual que un tic de IA. Un toque que se note
  pegado se elimina.

## 3. Cómo se escribe un capítulo (frente B)

- Lee: `instrucciones-redactor.md`, `datos-fijos.md`, `motivos.md`, `guia-de-voces.md`, la
  entrada de la escaleta y la parte (`partes/0N-*.md`), y los **dos capítulos anteriores** del
  mismo POV. No más (cuota).
- Escribe con subagente o tú mismo, **máx. 1 capítulo a la vez por subagente y máx. 2
  subagentes simultáneos en toda la noche**. Nada de lanzar 6 en paralelo: así se agotó la
  cuota la primera noche.
- **No termines tu turno con subagentes vivos** (relevos 1–4 de la noche del 22: los subagentes lanzados
  en segundo plano murieron con el turno del agente y no entregaron nada). Lanza, sigue trabajando, y
  espera su entrega (o su fallo) antes de cerrar.
- Al terminar cada capítulo: `wc -w`, grep de palabras prohibidas, grep de tics, escribe un
  resumen de 150 palabras en `resumenes/NN-nombre.md` (para que los siguientes agentes no
  tengan que releer el capítulo entero), marca en `escaleta.md` el estado, refresca el lock,
  anota en la bitácora.
- Rango: 2.500–4.500 palabras, lo que la escena pida. Un POV. Termina en gancho. El libro no
  tiene meta de páginas; solo un tope duro de 800 páginas (~264.000 palabras, a ~330 por página).

## 4. Auditorías y reescrituras (frentes C y D)

- Auditar con subagente **distinto del que escribió**, con la rúbrica de
  `src/relatos/_trabajo/criterios.md` (nota 1–10 y cita textual del peor pasaje).
- Una auditoría produce un informe en `informes/`; no se reescribe «a ojo»: se reescribe lo que
  el informe señala, y se vuelve a medir.
- Capítulo con nota < 8 en gancho, voz o naturalidad → reescritura obligatoria.

## 5. Relatos nocturnos (frente J) — solo con el tiempo que sobre

Condiciones, **todas**:

1. El libro 1 tiene una **versión final recontrarevisada**: B completo (34/34), C hecho al
   menos dos pasadas (canon+continuidad, y estilo+tics), D aplicado, H hecha (lectura ciega
   completa), y `estado.md` lo declara con la línea «VERSIÓN FINAL RECONTRAREVISADA: sí» y la
   fecha. Si esa línea no está, **no se escribe ningún relato**: el tiempo se usa en pulir el
   libro.
2. Quedan al menos 90 min antes de las 06:30.

Cómo son (modelo: los cinco de `src/relatos/` que ya pasaron al epub, pero más cortos):

- **3.500–6.000 palabras**: para leerse en una noche antes de dormir. (Los actuales miden
  6.800–9.000.)
- Independientes, en sintonía con el libro resultante: Terrahonda, la Concordia, las crecidas,
  el sonido y el silencio, las comadres, los objetos-alma. Sin personajes ni tramas de las 34
  capítulos; guiños mínimos.
- Mismas reglas que `src/relatos/README.md` y `criterios.md`: palabras prohibidas, tics de IA,
  final que es un hecho, personajes con voz propia, nada de lección.
- Ruta: `src/relatos/nocturnos/NN-titulo.md`, con front-matter `estado: borrador`. **No** se
  mezclan con los cinco del epub ni se tocan esos.
- Cada relato: borrador → revisión crítica con subagente independiente (rúbrica) → reescritura →
  segunda revisión → solo entonces anota en la bitácora «relato NN: 2 revisiones, nota X».
  Un relato sin las dos revisiones no cuenta.
- Si el tiempo no alcanza para el ciclo completo de un relato, no empieces uno.

## 6. Cuota

- Si una llamada falla con «session limit» / HTTP 429 / «usage limit»: **no reintentes en
  bucle.** Anota en la bitácora la hora y lo que quedó a medias, borra el lock y termina. El
  siguiente disparo del schedule retoma cuando la cuota se haya reiniciado.
- Nada de dejar trabajo a medias sin anotar: una escritura parcial va en
  `_trabajo/pendiente/NN-nombre.md`, no en `capitulos/`.

## 7. Informe de la mañana (obligatorio, el último agente antes de las 06:30)

Escribe `informe-de-la-manana.md` con, **para cada frente A–J**:

- qué se hizo (archivos y palabras, verificados con `wc -w`, no de memoria),
- qué NO se hizo y por qué (cuota, falta de tiempo, bloqueado por otro frente),
- estado resultante.

Y al principio: horas reales trabajadas (suma de entradas de bitácora), cortes por cuota
(hora y duración), y lista de decisiones tomadas que el autor debería conocer. Si algo no se
trabajó, se dice sin adornos.

## 8. Prohibido

- Commits, pushes, ramas nuevas.
- Tocar `src/relatos/01..05` (ya están en el epub).
- Borrar capítulos escritos (se mueven a `_trabajo/descartes/`).
- Escribir «hecho» sin haber medido.
