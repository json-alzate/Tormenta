# Informe de la mañana — noche del 2026-10-22 al 23

> Rehecho por el **relevo 5** a las 05:29. Sustituye al provisional de las 02:15. Las cifras de palabras
> se midieron con `wc -w` sobre la prosa, sin front-matter ni bitácoras (`sh _trabajo/compilar.sh`,
> 05:29). Las horas salen de la bitácora, de `date` y de `stat`, no de memoria. Si un relevo trabaja
> después de esta hora, añade su tramo al final.

## En una línea

**El libro 1 está completo:** prólogo + 34 capítulos, **121.702 palabras de prosa** (≈ 369 páginas a 330 por
página; tope de 800). Pasó por auditoría de estilo, auditoría de canon y continuidad y reescritura los 35
capítulos, y por **dos lecturas ciegas completas** (enganche medio 8,4–8,6 en la primera mitad y 8,1 en la
segunda). **No** se declara «versión final recontrarevisada»: falta una lectura de comprobación de los
últimos arreglos.

## Horas, cortes y decisiones

- **Arranque:** 2026-10-22 21:26 (`.inicio_epoch_noche`).
- **Tramos trabajados:** relevo 1, 21:31–23:38 (2 h 07 min) · relevo 2, 00:30–00:37 (7 min) ·
  relevo 3, 01:30–02:15 (45 min) · relevo 4, 03:00–03:04 (4 min) · relevo 5, 04:00–05:29 (1 h 29 min).
  **Total ≈ 4 h 32 min de trabajo efectivo** en una ventana de 9 h. Los subagentes trabajaron en
  paralelo dentro de esos tramos, nunca más de 2 a la vez.
- **Cortes:** 23:38–00:30, 00:37–01:30, 02:15–03:00 y 03:04–04:00 (≈ 3 h 20 min perdidas).
  **Ningún archivo trae un error de cuota.** Los relevos 1–4 murieron todos pocos minutos después de lanzar
  subagentes en segundo plano, y esos subagentes no entregaron nada: el cap. 25 (dos veces) y las
  auditorías 19–24, 29–30 y 31–34. La causa más probable es que el agente cerraba su turno con subagentes
  vivos y el schedule los mataba con él. El relevo 5 no cerró el turno con ningún subagente vivo: lanzó 16
  y **entregaron los 16**. La regla ya está en `protocolo-noche.md` §3.
- **Horas mal anotadas:** el relevo 2 anotó horas estimadas y el relevo 5 lo hizo dos veces. Todas se
  corrigieron con `date` y `stat`.
- **Decisiones que el autor debería conocer.** Están todas en `docs/decisiones-abiertas.md` (bloque «Tomadas
  por los agentes de la noche») o en `datos-fijos.md`:
  1. **Sin Dios ni santos, ni siquiera en las comparaciones.** El libro del barco es la ***Relación del
     bergantín Úrsula***, ya no «Santa Úrsula». Queda el rezo a las Ánimas.
  2. **Sin química moderna:** fuera el carburo (cap. 4) y los carros del hielo (cap. 14).
  3. **Néstor pasa cuatro crecidas fuera de casa en la crecida 2.** Casimira muere en −11.
  4. **Basterra vuelve de Cañada con 900 de sus 11.000** y sin Silla. Se vende al Martillo y lleva una
     columna en Siete Cruces (cap. 32).
  5. **Otón cruza al Páramo como Casiano Berrío** (26) y pierde la uña larga. Juega por monedas en **Los
     Frailes** (28, 30, 34).
  6. **El papel de Eulalia** va escondido en el cencerro sin badajo (30) y le llega a Duarte por Tomasa,
     encima del pan (32). «*Hijo.*» lleva el cascabel dentro (32–33).
  7. **La flota son 64 velas** desde la oferta del 23, donde antes decía 40. Las 23 que no flotaban (cap. 7)
     van a remolque. La noche de la coronación de Candela zarpa hacia la **ensenada de los Alcatraces**
     (nombre inventado esta noche, al norte de la Costa). Allí carena **la seca** y embarca a los 9.000 del
     Norte. Nadie la ve en la boca del Mediano hasta la primera noche del agua de la 8.
  8. **«Te presto la flota. Me la cobras después.» no se tocó.** El lector ciego lo leyó como errata, porque
     el que presta es el que cobra. Se dejó a propósito con el sentido de «cobrársela a alguien», que es
     vengarse: Candela le está avisando. **Si no era la intención, hay que cambiarlo a «Me la pagas
     después»** (caps. 28 y 29, `guerras` §8).
  9. **La compuerta de las Tres Marías** está en la loma que cierra por el norte el Valle de las Siete
     Cruces, a tres jornadas de Vado Quieto. Las cruces se cuentan desde ella: 1.ª al norte, 7.ª en la boca.
     Se cambiaron el 18 (que la ponía junto a Vado Quieto) y el mapa.
  10. **La cocinera de Tovar trabaja en su casa «desde la seca»** (13), no desde hace veinte crecidas.
      Llega después de que Zenobia pregunte «¿Y quién le habla a Tovar?» (6), así que queda como pista.
  11. **La torre del reloj** de los clímax de Otón (12, 15, 34) es la de la casa Grieta, que asoma por encima
      del palacio. Casiano murió en la ronda de las cornisas del palacio, no en esa torre.
  12. Secundarios con otro nombre para que no choquen: Anselmo → **Teódulo** Pardo (prólogo) y Saturio →
      **Eliseo** Chía (22).

## Frentes

| # | Qué se hizo esta noche (verificado) | Qué no y por qué | Estado |
|---|---|---|---|
| A | Informes de diseño aplicados a la escaleta (columna «cielo») y a datos-fijos (relevo 1, 21:36) | — | ✅ |
| B | **Se escribieron los 22 capítulos que faltaban** (05, 09, 13, 16–34). Prólogo + 34 = **121.702 palabras**; los 34 capítulos entre 2.500 y 4.500 (el prólogo, 2.259). Escritos por subagentes: 05, 09, 13, 16–25 y 27. Escritos por el relevo 3 sin subagente: 26 y 28–34 (después los auditaron y reescribieron otros) | — | ✅ 34/34 |
| C | **Estilo y tics, los 35**, con auditor independiente: inf. 04, 06, 07, 08, 10, 11 + 11c, 12. **Canon y continuidad, los 35:** inf. 05 (00–16) y 13 (17–34). **Segundas auditorías** de los 11 capítulos que sacaron < 8: 03, 04, 08, 10, 11, 14, 15 (inf. 09) y 25, 29, 30, 34 (inf. 15, 15b). Todos pasan; el 34, 9/9/8, «cierra con un hecho, sin lección» | — | ✅ |
| D | Reescrituras según informe en los 35 (04b, 06b, 07b, 08b, 10b, 11b, 11d, 12b). Esta madrugada: 29–34, con reescritura obligatoria del 34 (se rehicieron la apertura y el parapeto; «—Otón —dijo su padre—. Sube.» se conserva) y 12 retoques de las reauditorías | — | ✅ |
| E | Mapas: `terrahonda-sillas`, `los-tres-mundos`, `ciudad-alta`, `parte-3-movimientos`, `siete-cruces` (corregido esta madrugada: las cruces iban numeradas al revés). Genealogías: `casas-libro-1.svg`. Todo validado con `xmllint` y revisado en render | No hay mapa de Vado Quieto de cerca | ◐ |
| F | Biblia al día con lo decidido: `datos-fijos`, `cronologia`, `guerras-de-la-sucesion` §9, `decisiones-abiertas`, `partes/04`; archivos nuevos: `ciudad-alta.md`, `orden-de-la-mesa-puesta.md`, `la-cola-y-el-consejo.md`, `la-tabla.md` | Promover a canon lo que está en borrador es decisión del autor | ◐ |
| G | «En la página» en 9 fichas; `reparto-menor.md` con unos 35 personajes; `genealogias.md`; `hermanas-polder.md` con la flota | — | ◐ |
| H | **Dos lecturas ciegas completas**, cada una con dos lectores que no leyeron la biblia: inf. 14/14b (enganche 8,6 / 8,1) y 16/16b (8,4 / 8,1). Según el lector, el final (32–33) es «lo mejor del libro». **Tres vueltas de pulido** (14c/14d: 21 arreglos; 14e/14f: 46 ediciones de tramos lentos y repeticiones; 16c/16d: 32 arreglos). Encabezados de fecha unificados. Front-matter de los 35 en `borrador-2`; escaleta con los 35 «revisado». Compilador: `_trabajo/compilar.sh` → `_trabajo/manuscrito-libro-1.md` | No hay compilación de imprenta: no hay pandoc ni generador de epub en el repo | ◐ |
| I | — | **No declarada.** La 2.ª lectura ciega dijo «todavía no, pero cerca». Sus arreglos se aplicaron a las 05:29 y no han tenido otra lectura | ☐ |
| J | Ningún relato nocturno | Bloqueado por el protocolo §5: no está I, y desde las 05:00 ya no quedaban 90 min | ☐ |

## Lo que el autor tiene que leer o decidir

1. **El cap. 34** (cierre del libro, reescrito esta madrugada) y **los 32–33** (Siete Cruces).
2. **La decisión 8** («Me la cobras después») y **la 7** (la flota y la ensenada de los Alcatraces).
3. **«la Vela» y «vela».** La noche del Estruendo y la hora («la cuarta vela») se confunden en 15–18. No se
   arregla con una frase: hay que elegir otra palabra para una de las dos.
4. Pendientes menores (ver `informes/16c-…` y `16d-…`): los «once años» de la lectora en c1 y c2, que
   datos-fijos redondea a propósito; la segunda entrada de Néstor en Vado Quieto (25); en el 18, la Ciénaga
   no tiene lugar fijo; Duarte desaparece del libro tras el «Abrió.» del 32 (el lector ciego echa de menos
   un plano suyo).
5. `tools/lint-canon.sh` marca «sin estado» en los capítulos porque solo mira las 5 primeras líneas, y el
   `estado:` está en la 9. Es un falso positivo; no se tocó. Su lista de prohibidas no incluye «magia» ni
   «pensante».
6. Los informes más útiles de la noche son las lecturas ciegas `14`, `14b`, `16` y `16b`: lo que un lector
   de verdad no entiende.

## Añadido por el relevo 6 (06:00–06:03)

- Pasó los filtros a las 06:00. **No escribió ni reescribió nada**: con 30 min de ventana no cabía la lectura de
  comprobación de los 11 capítulos que tocaron 16c/16d, y no se lanzan subagentes que no puedan entregar antes
  del cierre.
- **Comprobación mecánica (H), medida a las 06:00 con `compilar.sh`:** 121.702 palabras de prosa, la misma cifra
  de las 05:29 (ningún capítulo se modificó después de las 05:28). Prohibidas 0, incluidas «magia» y «pensante»;
  «nubes negras» 1; dobles espacios 0; los 34 capítulos entre 2.500 y 4.500 palabras.
- Comprobé 4 de los arreglos de la 2.ª lectura ciega (en 06, 31 y 32): los 4 están en el texto.
- **Frentes:** A–G sin cambios desde las 05:29. En H solo se hizo esta comprobación. I sigue **sin declarar**:
  falta la lectura de comprobación de 01, 03, 06, 12, 15, 18, 20, 22, 31, 32 y 34, y es lo primero que toca la
  próxima noche. J, bloqueado.
- **Horas:** con este tramo, el total trabajado de la noche sube a ≈ 4 h 35 min.
