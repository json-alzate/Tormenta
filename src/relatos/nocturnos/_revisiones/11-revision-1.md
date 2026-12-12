# Revisión 1: «Mientras el río corra» (borrador del 2026-10-24, unas 5.380 palabras de prosa)

Los números con § son líneas del archivo.

## Comprobaciones

- **Palabras prohibidas:** el grep con `-w` no encuentra ajedrez, jaque, tablero, peón, hechicero,
  hechizo, conjuro, magia, portal, dimensión, plano astral, pensante, Dios, santo, iglesia, misa,
  tablas, mate, dama, alfil ni demonio. Pero **«peones»** sale en §27 («dos peones viejos»), y el
  `-w` no lo pilla porque es el plural de una palabra prohibida. Hay que cambiarlo (arreglo 1).
  «Torres» sale en §97 («ni cercas de piedra ni torres»): son edificios, no piezas, así que vale,
  aunque podría ser «murallas».
- **«como si»:** uno solo (§241), y además es de manual («como si no hubiera pasado nada»).
- **Frases marcadas del libro 1** («Como tú digas», «Como ustedes digan», «como usted diga»):
  no aparecen.
- **Diálogos:** con raya en todo el texto. La cursiva solo se usa para la línea escrita en el libro
  de lindes. Bien.
- **Nombres:** Teodomiro, Carrillo, Plutarco, Ardila, Escolástica, Atilano Pernía, Macario Oquendo,
  Chepe, Florentino, el Sesteadero, el Lerdo, la Vuelta Larga y el caño Morichal no salen en ningún
  otro archivo de `src/` (sin contar `_revisiones/` ni `estado.md`). Hay un choque leve: la vaca
  **la Lucera** (§245, §289) frente a **Filemón Lucero** del 09 (§11 del 09), que además también
  nombra a un animal con artículo («la Calandria»). Casilda y Leocadia Arce son canon. El
  «cuartillo» es la moneda chica del libro 1 (`datos-fijos.md`: 20 cuartillos = un sello).
- **Canon del Sur:** cuadra. Llanura, ríos lentos, ganado, sin fortalezas porque nadie ha querido
  nunca invadirlo (§97: «y si alguna vez venía se iba a aburrir»), los Arce como «la Casa»,
  Leocadia en la Silla después de doña Casilda. El chisme de que Leocadia firma sin leer (§105)
  es buena ironía para quien sabe que «la Mansa» es la jugadora más fina de los cuatro: no
  contradice el canon, lo esconde. Las crecidas cuentan años y «por agua» cuenta estaciones; la
  Tapa y la costumbre de no mirar arriba cuando truena (§293, una sola línea) están bien usadas.
  Los Gremios de Río (§97) son canon.
- **El encargo:** se cumple. El motor es un trato entre personas (el arriendo, el café, la
  zanja). El humor es seco y de llanura. **No hay prodigio sonoro**: el único ruido que importa
  es el barranco que se cae (§293), y es físico. El «loro que no hablaba» (§27) se lee como un
  guiño al fondo agotado y no molesta. El final es un hecho y no hay lección.
- **Recursos gastados:** no hay viudas, entierros, sorderas, narradora vieja, niñas de trece
  crecidas, recaudador que cuenta ni pariente reconocido por la mano. Ecos con la serie:
  1. **El segundo párrafo** abre «Se lo contó Escolástica, su mujer, que…» (§11). Es el mismo
     esqueleto que el arranque prohibido «Se lo había puesto su padre/madre, Fulano…» (07: «Melitón
     Lezcano, su padre, la puso»; 08: «Su mamá, Ercilia, se lo buscó»). Obligatorio (arreglo 2).
  2. **La primera frase** sigue la fórmula de la casa: «Nombre Apellido + una vida o un hecho en
     una línea + y [remate irónico]», como en el 01, el 03 y el 06. No está en la lista de
     prohibidos y esta funciona muy bien, así que solo lo anoto.
  3. **El final** pone monedas en la palma de una mano, como el cierre del 04 («moneda por
     moneda» en la mano de la Genara). Tienen funciones distintas y se tolera, pero no conviene
     leer los dos seguidos.
  4. Café, chinchorro, horcones y corredor coinciden con el 01 y con el 03 (que termina con
     café). Es vocabulario de tierra caliente y no lo cuento como defecto.
- **Cuentas y tiempos:**
  - Cuarenta crecidas desde el reparto, quince de servicio, el abuelo del fiel que escribe la
    línea, el fiel de unas veinte crecidas, Chepe de once: todo cuadra. Que Casilda estuviera en
    la Silla hace cuarenta crecidas es compatible con la cronología (Leocadia hereda en la −12).
  - **Las estaciones fallan en un punto.** La crecida pasa en el agua (§11). El fiel tarda un mes
    (§105) y la seca llega después (§241). Pero §93 dice que la corriente del Lerdo nuevo «no se
    le iba a calmar en toda la seca», cuando todavía es agua. Y en §123, a mes y pico, ese mismo
    río «ya había bajado y corría manso otra vez». Luego §241 vuelve a decir que «se volvió
    perezoso a la semana». Son tres afirmaciones que no casan (arreglo 3).
  - El plazo de §187 («antes de que acabara la seca») se entiende como la seca que viene. Vale.
  - Zanja de una vara de ancho, uno o dos palmos por noche, en un tapón de veinte varas y alto
    como una vaca echada, desde un mes después de firmar hasta las primeras lluvias. Es
    verosímil, sobre todo con dos palas.
- **Geografía del meandro:** la idea es clara y buena. La casa está en la Vuelta (el lóbulo de
  dentro del meandro), el cuello queda detrás, el río corta el cuello y la Vuelta queda entre el
  agua quieta y el cauce nuevo. Así la casa pasa a la orilla de Plutarco y los potreros de
  Teodomiro se quedan en la suya. Fallan tres detalles:
  1. §11, antes de la crecida: Teodomiro cruza el cuello «hacia sus potreros **de la otra
     orilla**, a pie y sin mojarse». Si se cruzan por el cuello, están en *su misma* orilla. Si
     estuvieran en la otra, el reparto «cada cual con su orilla» ya estaría roto desde el
     principio, y todo el pleito descansa en eso (arreglo 4).
  2. §263 y §265: la «punta de la Vuelta» es donde el río se metió por el cuello, o sea a unas
     decenas de varas de la cocina (§13: «a treinta varas del fogón»). Pero §265 dice que Plutarco
     cruzaba el barro de la vuelta «a media legua de ahí», y él cruza para llegar *delante de la
     casa* (§43, §243). Además, «punta» hace pensar en el extremo del lóbulo, que sí está a media
     legua. El lector se pierde justo cuando hace falta saber si Plutarco podía ver la zanja desde
     su camino (arreglo 5).
  3. §297: el cauce nuevo queda «tapado arriba con el barro de la zanja derrumbada». Pero la
     zanja estaba en el tapón de la vuelta vieja, no en la boca del cauce nuevo. Lo que debería
     taparlo es el barranco que se cae (§293), y eso ya está preparado en §123 («barrancos
     pelados de tierra roja que todavía se desmoronaban de a poquito»). Hay que usar lo que ya
     está sembrado (arreglo 8).
  - La vaca de Teodomiro «en la orilla de los bancos» (§321) pudo cruzar en la seca por el cauce
    perezoso y el barro. Vale, y si es la Lucera, mejor que no se diga.
- **Quién sabe qué:**
  - Escolástica sabe de la zanja y no pregunta (el sebo, §263). Lo bueno es que no queda claro si
    la cláusula de §227 inspiró la zanja o la anunció. Eso funciona.
  - Plutarco entiende la cláusula en el acto (§235, «los ojos chiquitos»). Sabe de la zanja antes
    que el Sesteadero (§267, «hormiga grande») y cava él también (§281). Teodomiro lo descubre por
    la pala marcada. Nadie lo dice nunca en voz alta. Está muy bien llevado.
  - **Un hueco de lógica en la cláusula (§227–233):** según el precedente del caño Morichal
    (§171), si el río vuelve, la linde vuelve con él. Entonces «mientras el río corra por donde
    corre hoy» no añade nada legal, y un lector atento puede preguntarse para qué la pide
    Escolástica. Como gesto (la declaración de guerra que Plutarco entiende) funciona, pero
    conviene cerrarle la puerta al lector con una línea (arreglo 7).
- **El humor:** funciona casi siempre porque nadie se ríe de sus propias gracias. Lo mejor:
  - «aunque llegara a quitarla» (§49);
  - «Lo que no corre se llama charco, o se llama Teodomiro» (§131), con la vuelta de «antes se
    movía Teodomiro» (§279);
  - «le dijeron que se callara porque tenía interés» (§159);
  - «Lo escribió mi abuelo, señora. / —Pues eso.» (§177–179);
  - «eso no era un arriendo, que eso era una visita» (§237);
  - «cavó esa noche con la otra, que estaba mejor afilada» (§285).

  Se explica en tres sitios:
  - §97: «y su nombre lo decía todo de lo que pasaba allí:», que es un dos puntos teatral que
    anuncia el chiste.
  - §105: «porque en el Sur nada de lo que se firmaba cambiaba nada». Explica el chiste y además
    lo contradice el propio relato, donde una línea escrita le cambia la casa de orilla a un
    hombre.
  - §307: la lata de Macario. No se entiende y apaga el clímax (es el peor pasaje).
- **Tics:**
  - Un «como si».
  - Cuatro dos puntos narrativos de efecto (§11, §97, §111, §297). Se aceptan.
  - «un rato largo» tres veces (§27, §235, §327) y «un rato» ocho veces en total.
  - «secándose las manos en el delantal» tres veces (§73, §203, §313). La de §203 («aunque las
    tenía secas») es la buena; las otras le quitan fuerza.
  - Las enumeraciones con «y… y… y» (§63, §123, §297) son de habla y no suenan automáticas.
  - No hay aforismos de cierre, salvo el del libro de lindes («el que vive en orilla de río vive
    de prestado», §171), y ahí es legítimo porque es la voz de un texto legal, y Escolástica lo
    desmonta enseguida.
  - «una agua quieta» (§13): en narración, «un agua».
- **Lo que no se usa:** la cadena de medir con «un anillo de cobre cada diez varas» y el muchacho
  que la carga (§109) no vuelven a salir. Chepe «la letra más bonita del camino» (§99) se paga a
  medias con «borrar la puerta» (§183), así que se queda.

## Notas (1–10)

| Criterio | Nota | Comentario |
|---|---|---|
| **Global** | **8** | El mejor motor de trato de la serie, y con dos viejos que no se dicen nada. Lo bajan los fallos de coherencia, que se arreglan en una tarde. |
| **Gancho** | **9** | La primera frase es redonda («se acostó en su tierra y amaneció en la de su compadre… el café estaba aguado») y las secciones empujan (§39, §93, §183, §285). Hay que cambiar el arranque del segundo párrafo, que repite una fórmula de la serie. |
| Tensión sostenida | 8 | Baja en §97–105 (pulpería, Gremios, Leocadia: tres bloques de ambiente seguidos antes del fiel) y en §241–259 (la rutina de la seca), aunque en ese tramo la rutina es justo lo que se cuenta. La zanja lo levanta. |
| Personajes | 9 | Tres voces distintas: Teodomiro en monosílabos, Plutarco charlatán y medidor, Escolástica imperativa («Dígame qué quiere»). La soledad de Plutarco se cuenta sin decirla: siete cuartos y seis vacíos, el loro mudo, «Café. A la tarde. En este corredor.» |
| **Voz** | **9** | Narrador de llanura, irónico y sin prisa, mantenido de principio a fin. No hay símiles decorativos en serie. |
| Imagen | 9 | Las moscas que andan a pie por los lomos (§111), la boñiga con el tábano encima (§161), los horcones que suenan a piedra y el del comején (§53), la pala con la P quemada (§281), la ampolla del tamaño de un cuartillo (§287), la mosca en la palma abierta (§329). |
| Peso | 7 | Es comedia. El peso está en §211–213 y §281–285 y basta, pero no hay nada inquietante (tampoco hacía falta). |
| **Final** | **9** | Es un hecho: los dos cuartillos, Escolástica que se los guarda, «a qué hora era mañana». Es inevitable (el café era lo que Plutarco quería) y sorprendente (ahora lo paga). Nadie explica nada. |
| Encargo (sustituye a «la línea») | 9 | Trato, humor seco, sin prodigio sonoro, sin lección. |
| Coherencia | 7 | Estaciones (§93), orillas antes de la crecida (§11), la punta y la media legua (§263–265), qué tapa el cauce nuevo (§297) y una cláusula que legalmente sobra (§227–233). |
| **Naturalidad** | **8** | Pocos tics. Hay que corregir «peones», «una agua», el «como si» de manual y tres explicaciones de chiste. |

Ninguna nota de gancho, voz o naturalidad baja de 8, así que no hay que reescribir partes enteras.

## Veredicto

**Pasa con corrección.** Los arreglos obligatorios son puntuales: una palabra prohibida, un
arranque repetido, tres fallos de coherencia geográfica y de estaciones, y el peor pasaje. Ninguno
toca la estructura.

## Peor pasaje

§307:

> Macario Oquendo, que había apostado otra vez por Carrillo, cobró lo suyo y se lo guardó en la
> misma lata donde llevaba la cuenta de la sal de dos secas, y no lo borró de la lata.

Llega justo después de «Se lo dijo a nadie. El café estaba bueno.», que es el mejor remate del
relato, y lo enturbia:
- No se sabe qué es «lo» en «no lo borró». La sintaxis lo pega a lo cobrado y el sentido a la
  deuda.
- Las apuestas estaban en tiza en la puerta (§99), y ahora la cuenta está en una lata, sin
  preparación.
- El chiste (cobra a los apostadores *y* sigue cobrándole la sal a Carrillo) contradice la lógica
  de §103 sin que se note que es a propósito.
- Repite la fórmula «la sal de dos secas».

## Arreglos

1. **Obligatorio. §27, palabra prohibida.** «Vivía en los bancos con dos peones viejos» → «con dos
   mozos viejos» (o «dos llaneros viejos»; «vaqueros» no, que ya lo son ellos en §23).

2. **Obligatorio. §11, arranque repetido.** «Se lo contó Escolástica, su mujer, que se había
   levantado a oscuras a soltar los becerros y había encontrado el río detrás de la casa.» Repite
   el esqueleto «Se lo [verbo] Fulano, su [pariente]» del segundo párrafo (07, 08). Propuesta:
   «Escolástica se había levantado a oscuras a soltar los becerros y se había encontrado el río
   detrás de la casa. Coló el café sin prender la lámpara, y no le dijo nada hasta que él tuvo la
   taza en la mano.» De paso explica el café aguado sin decirlo. El resto del párrafo («El Lerdo
   había pasado toda la vida…») sigue igual.

3. **Obligatorio. §93 (y §123, §241), las estaciones.** «contra una corriente que no se le iba a
   calmar en toda la seca». Todavía es agua, y en §123 la corriente ya está mansa. Propuesta:
   «contra una corriente que tardó semanas en calmarse». En §241, para no repetir el
   amansamiento y quitar de paso el único «como si»: «Vino la seca. El Lerdo nuevo se acomodó en
   su cauce, y el agua quieta se fue encogiendo…» (fuera «se volvió perezoso a la semana, como si
   no hubiera pasado nada y la casa de los Carrillo hubiera estado siempre del otro lado»).

4. **Obligatorio. §11, las orillas antes de la crecida.** «por ahí cruzaba Teodomiro el ganado
   hacia sus potreros de la otra orilla, a pie y sin mojarse» → «hacia sus potreros del otro lado
   del cuello, a pie y sin mojarse». Si no, antes de la crecida Teodomiro ya tenía tierra en la
   orilla de Plutarco, y «cada cual con su orilla» no se sostiene.

5. **Obligatorio. §263 y §265, la punta y la media legua.** «se iba río arriba hasta la punta de
   la Vuelta, donde el Lerdo había empezado a meterse por el cuello» y luego «Plutarco cruzaba el
   barro de la vuelta todas las tardes a media legua de ahí». La boca del cuello está a unas varas
   de la cocina (§13), y Plutarco cruza para llegar delante de la casa. Propuesta:
   - en §263, «se iba río arriba hasta la boca del cuello, donde el Lerdo había empezado a
     meterse la noche de la crecida»;
   - en §265, «Plutarco cruzaba el barro de la vuelta todas las tardes por lo ancho, de cara al
     corredor, y desde ahí la boca del cuello quedaba tapada por la cocina. Pero una tarde…»;
   - y cambiar «punta de la Vuelta» por «boca del cuello» también en §281 y §293.

6. **Obligatorio. §307, el peor pasaje.** Basta con cortarlo y dejar «se pagaron las apuestas sin
   que nadie discutiera nada, que fue lo más raro que pasó en toda la crecida». Si se quiere
   conservar el chiste, que vaya claro y en la puerta, que es donde está la tiza: «Macario
   Oquendo, que había apostado otra vez por Carrillo, cobró, borró la puerta y dejó en una
   esquina, sin tocarla, la cuenta de la sal.»

7. *Recomendado. §231–233, la cláusula que legalmente sobra.* Después de «Usted dijo que la linde
   va con el agua que corre. Pues eso.», añadir:
   > —Eso ya lo dice el caso del caño Morichal, señora.
   >
   > —Pues que lo diga dos veces.

   Cierra la pregunta del lector y suma un chiste de Escolástica a la altura de §179.

8. *Recomendado. §297, qué tapa el cauce nuevo.* «el Lerdo nuevo había quedado tapado arriba con
   el barro de la zanja derrumbada» → «el Lerdo nuevo había quedado tapado arriba con su propio
   barranco, el rojo, que se le había venido encima». Usa lo sembrado en §123 y deja claro que el
   ruido de §293 era eso.

9. *Recomendado. §245 y §289, el nombre de la vaca.* «la Lucera» choca con Filemón Lucero del 09.
   Propuesta: «la Pintada» o «la Mariposa».

10. *Recomendado. §105, chiste explicado.* Cortar «, porque en el Sur nada de lo que se firmaba
    cambiaba nada,». Queda «firmaba en la Casa todo lo que le ponían delante del tintero, sin
    leerlo, y que desde que tenía la Silla había firmado tres veces la misma venta de un toro sin
    que nadie se diera cuenta». El chiste aguanta solo y deja de contradecir el relato.

11. *Recomendado. §97, chiste anunciado.* «y su nombre lo decía todo de lo que pasaba allí: los
    arrieros paraban…» → «y lo que pasaba allí era su nombre: los arrieros paraban…», o mejor
    quitar la frase y empezar «Los arrieros paraban a mediodía…».

12. *Recomendado. §13, gramática.* «había ahora una agua quieta» → «un agua quieta».

13. *Recomendado. Repeticiones.* «un rato largo» en §27, §235 y §327: dejar la de §327 (la de la
    mano) y cambiar las otras (en §27, «Estuvo mirando la casa de Teodomiro de un extremo al otro,
    sin prisa»; en §235, «giró la cabeza y miró a la comadre con los ojos chiquitos»). En §313 quitar
    «secándose las manos» para que la de §203 quede sola.

14. *Recomendado, para acercarse a las ~4.800 palabras (unas 400–500 menos).* Por orden de
    rendimiento:
    - §109: cortar la cadena de medir y al muchacho («Venía en una mula parda. Se llamaba Atilano
      Pernía.»). Unas 40 palabras.
    - §123: la procesión «el fiel delante… y el Sesteadero entero detrás de Escolástica» se queda.
      Se puede quitar «primero hasta el Lerdo nuevo, por la parte de atrás de la cocina, y después
      hasta el agua quieta, por delante», y abreviar la descripción del agua verde, que repite §105
      y §241. Unas 50.
    - §97: el bloque de los Gremios es bueno, pero, sumado a §99 y §105, son tres paradas de
      ambiente seguidas. Se puede dejar en «Lo último que había pasado en el Sesteadero era una
      lancha de los Gremios de Río con el timón roto, cinco crecidas atrás. Todavía se hablaba de
      que uno se bañaba con la camisa puesta.» Unas 40.
    - §187: la explicación del fiel puede quedarse en una frase. Unas 30.
    - §263: quitar medidas («de una vara de ancho», «a dos palmos de hondo por noche, si la tierra
      estaba blanda, y a uno si no» → «un palmo o dos por noche») y lo de regar la tierra. Unas 40.
    - §297: abreviar el espejo de la apertura. Basta con «En los bordes boqueaban los bocachicos.
      Las garzas habían llegado antes que la luz.»; la lista anterior sobra. Unas 30.
    - §241: con el arreglo 3 se van unas 20.
    - §307: con el arreglo 6, unas 40.
    - §111: quitar «Las mujeres se sentaron en el suelo debajo del mango con los niños en las
      faldas». Unas 15.

15. *Opcional. §97.* «ni cercas de piedra ni torres» → «ni cercas de piedra ni murallas»: aleja
    cualquier sombra de pieza en una saga que evita el vocabulario del juego.
