# Revisión 2: «Fiado» (borrador reescrito del 2026-10-23, 5.293 palabras sin front-matter)

Los números con § son líneas de `06-fiado.md`.

**Comprobaciones.**

- **Palabras prohibidas:** 0. Busqué ajedrez, jaque, tablero, peón, hechicero, hechizo, conjuro,
  magia, mágico, portal, dimensión, plano, astral, pensante, Dios, santo, iglesia, misa, demonio,
  mate, tablas, torre, dama y alfil. No hay ni falsos positivos («camisa» no sale). Los únicos
  «como si» son en realidad «como siempre» (§181). «Igual que» sale 2 veces (§51, §129). *Como tú
  digas* y *Como ustedes digan* no salen. Tampoco salen «muda», «silencio» ni «Arriendo».
- **Nombres propios** (`grep -rn -i` en `src/`, sin contar `_revisiones/` ni `estado.md`): Aminta,
  Galván, El Remiendo, Ninfa, Celsa, Puello, Tobías, Marimón, Otero, Toño, Dorila y callejón del
  Tamarindo dan 0 fuera de este relato. Sixta ya no sale. Hay un **roce leve**: el muerto del
  nocturno 01 es Celedonio, y lo llaman **«Cele»** en los estribillos (§101, §167, §207, §281 de ese
  relato). «La seño Celsa» se le parece por las tres primeras letras. Como Cele es un hombre y
  Celsa siempre va con «seño», no creo que haga falta otro cambio de nombre (y serían 13). Lo dejo
  anotado por si se quiere afinar. La Tapa, las crecidas, la seca y el agua, el cuartillo y la
  goleta de la sal son del mundo.
- **Sintonía con la Costa:** encaja con lo que `terrahonda.md` dice de Puerto Candela («llueven
  pájaros… la fiebre amarilla vuelve cada cinco»; «calor… deuda y música»). El relato usa las
  tijeretas y la fiebre cada cinco crecidas, y además convierte la deuda y la música en el fiado y
  el pregón. El puerto no se nombra, y está bien que no se nombre.
- **Recursos gastados:** no hay sorderas, viudas, entierros, consejo susurrado a un dormido,
  narradora vieja, caracola, campana, pértiga ni sortija. Se repite la ponchera, que ya estaba en el
  02, pero con otro uso. Es menor.
- **Libro 1.** No salen mudas ni el Silencio, y no hay comadres. La premisa (una voz que se va
  sola y una boca que se mueve sin sonido, §87) está en la misma familia que el libro, pero no lo
  toca: la voz es suya, vuelve al final y nadie la arrienda. Lo admito como sintonía. **Hay un eco
  de frase nuevo** que la revisión 1 no vio. En el cap. 33 (Cornejo), en el clímax: «por debajo de
  todo eso, *sin saber que lo oía*, el croar de diez mil ranas… Lo oyó cuando paró» y «Y se callaron
  las ranas.». En §141, en el mismo párrafo donde las ranas se callan como señal: «el carraspeo… que
  Ninfa había oído trece crecidas *sin saber que lo oía*». Las palabras son las mismas y la función
  también (un ruido de siempre que se nota cuando cambia). Las ranas que se callan se pueden
  quedar porque es un recurso común. La frase hay que cambiarla (arreglo 1). El eco con el cap. 10
  («En el barrio se sabía por la voz cuánto faltaba») quedó suavizado y ya pasa.
- **Coherencia interna.**
  - *Bollos:* 40 → 17 vendidos el día que cae = 23 («¡Quedan veintitrés!») → 6 = 17 (los cuenta
    Ninfa) → 5 = 12 → 7 = 5 (en la playa se oye «quedan once, quedan diez», que cuadra desde 12)
    → 4 = 1 («Quedó uno») → fiado = 0, y la ponchera aparece vacía. **Cuadra.**
  - *Días:* los fríos empiezan la noche del día 0. La seño Celsa viene el día 1. La voz sale la
    madrugada del día 3 («al tercer día se compone», y se cumple). Hay venta las madrugadas de los
    días 3, 4, 5 y 6, y el fiado es la del día 7. Son cuatro madrugadas de venta y la quinta es el
    final, igual que con la Dorila. El «Esta noche y mañana» de la seño Celsa (día 5) cuadra.
    Ictericia, encías, hipo y vómito negro van en buen orden.
  - *Edades:* Ninfa tenía 4 crecidas cuando le hicieron las rayas y ahora tiene 13, así que el
    carbón tiene nueve crecidas. La epidemia anterior fue hace cinco, cuando Ninfa tenía 8. La raya
    nueva queda a la altura de la cabeza de una niña de cuatro, que es la altura de la oreja de
    Ninfa sentada. **Cuadra.**
  - *Horario:* Aminta duerme hasta las dos y muelen a las dos. Ninfa vuelve al petate hasta el
    grito de la puerta, y en §77 se despierta «después de moler». **Cuadra.** Queda un tropiezo en el
    orden de la narración: §91 termina «A mediodía se despertó sin fiebre» y §95 empieza «A media
    mañana pasó la seño Celsa» (arreglo 5).
  - *Ruta:* §23 dice que el camino es Tamarindo → playa → mercado y que «hacía siempre el mismo
    camino». En la persecución (§145–151) la voz va Tamarindo → mercado → playa. Se puede leer como
    que la voz va donde hay quien compre, así que no lo cuento como arreglo.
  - *«con la ponchera llena»* (§55) choca con los 23 de 40 que Ninfa cuenta enseguida (arreglo 6).
- **Final:** es un hecho. La raya nueva, el bollo caliente en una ventana sin piedra, Ninfa comiendo
  y la voz ronca de Aminta preguntando «¿Quién se está comiendo lo mío?». No hay lección y la deuda
  queda abierta.
- **Tics:** «nadie» ×7, «despacio» ×5, «todavía» ×6, «rato» ×3: ya no se oyen. Lo que queda: un
  «quedarse» triple en la frase más importante del clímax (§195, peor pasaje); el «se sorprendió
  contándolo… y trató de dejar de contarlo y no pudo» (§139), que es pariente de «no pudo evitar»;
  y dos detalles de relleno que no cuento entre los arreglos: «los ojos grandes que tienen los niños
  cuando les falta comer» (§119) y «La noche fue larga.» (§185).
- **Costuras de la reescritura.** Casi todo lo aplicado quedó limpio. El mercado sin la muda
  funciona, y el «donde Aminta se paraba… y no se paró» le da un sentido a la escena. Hay dos
  marcas:
  1. Al quitar un «rato» en §211 quedó «pasándose el bollo de una mano a la otra», dos líneas
     después de «se lo tuvo que pasar de una mano a la otra» (§209). Se lee como un descuido.
  2. §213 dice «salió otra vez al quicio y se sentó» y dos frases más abajo «sin sentarse bien».
  Además, la frase de la molienda añadida al final de §45 se nota un poco pegada al párrafo de las
  rayas, pero no molesta.

## 1. Notas

| Criterio | Nota |
|---|---|
| Gancho | 9 |
| Voz / personajes | 9 |
| Naturalidad | 8 |
| Sensorial | 9 |
| Estructura y ritmo | 9 |
| Final | 9 |
| Sintonía con Terrahonda | 9 |
| **Global** | **9** |

La primera línea cierra una vida y abre el relato. Cada sección termina empujando a la siguiente
(«No se fíe.», «Venga para el patio», «amaneció amarillo», «Quedó uno.»). La cuenta regresiva es
exacta y el lector la va llevando sin que nadie se la recuerde. La ley del fiado se planta como
rasgo de carácter y se cobra en el clímax sin explicarse. Personajes: la seño Celsa, Tobías, las
Otero y el viejo de las nasas tienen dos trazos cada uno y suenan distinto. La naturalidad se
queda en 8 por la frase del clímax, el hipo y las dos costuras.

## 2. Peor pasaje

> La voz se paró en la mitad. Se quedó en el aire, sin terminar, sin el *frío*, y la calle se quedó
> callada de una manera en que no se había quedado en toda la fiebre: sin ranas y sin el serrucho de
> adentro.

(§195; comprobado con `grep -F`.) Es el momento más importante del relato, el silencio después de
«Uno fiado», y la prosa se afloja justo ahí. Hay tres «quedar» en dos frases. «Sin terminar» repite
lo que ya dice «en la mitad». Y «de una manera en que no se había quedado» es una abstracción del
tipo «el silencio se hizo pesado». Lo bueno está al final: el serrucho de adentro que se para, o
sea Aminta que deja de respirar. Hay que llegar a eso más rápido.

## 3. Arreglos finales

1. **Obligatorio (eco del cap. 33).**
   Actual: «y que Ninfa había oído trece crecidas sin saber que lo oía.»
   Nuevo: «y que Ninfa llevaba trece crecidas oyendo desde el petate sin haberle puesto nunca
   cuidado.»
2. **Obligatorio (peor pasaje).**
   Actual: «La voz se paró en la mitad. Se quedó en el aire, sin terminar, sin el *frío*, y la calle
   se quedó callada de una manera en que no se había quedado en toda la fiebre: sin ranas y sin el
   serrucho de adentro.»
   Nuevo: «La voz se paró en la mitad, sin el *frío*, y la calle se calló como no se había callado en
   toda la fiebre: sin ranas y sin el serrucho de adentro.»
3. **Obligatorio (costura, repite §209).**
   Actual: «Ninfa se quedó parada al lado de la hamaca, pasándose el bollo de una mano a la otra
   hasta que lo pudo aguantar en una sola, esperando oír caer un cuartillo debajo de la almohada.»
   Nuevo: «Ninfa se quedó parada al lado de la hamaca, con el bollo envuelto en el ruedo de la falda,
   esperando oír caer un cuartillo debajo de la almohada.»
4. **Recomendable (contradicción con «sin sentarse bien»).**
   Actual: «Ninfa salió otra vez al quicio y se sentó.»
   Nuevo: «Ninfa salió otra vez al quicio.»
5. **Recomendable (orden del día).**
   Actual: «A media mañana pasó la seño Celsa y le contó lo que se decía»
   Nuevo: «Después del café pasó la seño Celsa y le contó lo que se decía»
   (Recoge el «pidió café» de §91. Que Aminta esté despierta explica además el «Venga para el
   patio».)
6. **Recomendable (23 de 40 no es «llena»).**
   Actual: «El día que volvió con la ponchera llena»
   Nuevo: «El día que volvió con bollos en la ponchera»
7. **Recomendable (sintaxis ambigua: parece que Ninfa está en la esquina).**
   Actual: «y Ninfa esperó desde la esquina el *calientico* o el *se acabó lo que se daba*, y no oyó
   nada más.»
   Nuevo: «y Ninfa esperó a que sonara en la esquina el *calientico* o el *se acabó lo que se daba*,
   y no sonó nada más.»
8. **Recomendable (tic «no pudo evitar»).**
   Actual: «se sorprendió contándolo, como contaba los cuartillos y los bollos, y trató de dejar de
   contarlo y no pudo.»
   Nuevo: «se puso a contarlo, como contaba los cuartillos y los bollos, e iba por mil doscientos
   cuando se le quitó.»

Todos los textos actuales dan 1 resultado con `grep -F`. No se propone ningún nombre nuevo.

## 4. Veredicto

**Pasa.** El global es 9 y ninguna nota baja de 8. Se cumplió lo obligatorio de la revisión 1: la
muda y el trueno ya no están, el horario cuadra, el carbón tiene nueve crecidas, Sixta pasó a Celsa
y la venta abierta queda solo con su nombre. Lo que queda es de línea. El arreglo 1 quita un eco
literal del clímax del libro 1. El 2 aprieta la frase del clímax. El 3 borra la única costura que se
nota. Los otros cinco cuestan una frase cada uno y no tocan la trama, la cuenta ni el final.
