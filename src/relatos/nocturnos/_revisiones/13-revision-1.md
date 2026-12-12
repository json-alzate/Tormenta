# Revisión 1: «Del fondo de la olla» (borrador del 2026-10-24, 4.577 palabras de prosa)

Los números con § son líneas del archivo.

## Comprobaciones

- **Palabras prohibidas:** el grep pedido con `-iw` y sus formas (ajedrez, jaque, tablero/s,
  peón/peones, hechicero/a/s, hechizo/s, conjuro/s, magia, portal/es, dimensión/es, plano astral,
  pensante/s, Dios/es, santo/a/s, iglesia/s, misa/s), más mate, tablas, torre, alfil, dama y
  demonio, no encuentra nada. «Tablón» sale varias veces y siempre es madera. Vale.
- **«como si»:** uno solo (§31, «hablaba siempre como si estuviera al otro lado de una
  quebrada»). Es bueno y define a Gaitán. Los otros ocho «como» son de oficio («como lo cargan
  los paperos de la cuesta», «como se hace antes de una bajada larga»). Solo «igual que se mira
  el tiempo» (§245) es algo decorativo, y se tolera.
- **Moldes «no X sino Y»:** ninguno con «sino». Hay uno en diálogo, «Eso no es plato puesto,
  mano. Eso es mesa con invitados» (§79), que es voz de Gaitán y vale.
- **Tics de IA:** no hay «de repente», «susurró», «sintió que», «no pudo evitar» ni «un
  escalofrío». Lo que sí se repite:
  - Las negaciones en «nadie»: 17 veces. Pesan sobre todo las de silencio en la mesa: «Nadie en
    la mesa dejó de mirar su comida» (§81), «Nadie le contestó, porque no se podía» (§151), «Se
    quedó callado. Nadie dijo nada» (§155) y «Nadie habló» (§217). La de §81 es buena y las de
    §151 y §155 sobran (arreglo 12).
  - «Se quedó» sale 13 veces y «despacio» 6.
  - Tríada de inventario en §167 («un fardo pequeño, una olla, una cobija»). Es natural y se
    tolera.
- **Frases redondas:** §15 («y el camino no era de nadie») es tesis, pero trabaja: fija la regla
  que paga la escena de la talanquera, y se queda. §17 («aunque en las casas de arrieros se decía
  eso de casi todo») es humor y vale. §179 («Vender es un oficio») está en boca de Gumersindo y
  vale. La que sobra es §253 (peor pasaje).
- **Diálogos con raya**, sin comillas. No hay cursiva. Bien.
- **Nombres:** Dámasa Urquijo, Gumersindo, la Rengua, la Tiritona, Chuscal, Guatoque, Primitivo
  Gaitán, Lisandro, Eustorgio Lizcano, la Garbosa, la Zarca, la Pringosa, la Bermeja, la
  Comadreja, la Cuca y la Primorosa no salen en ningún otro archivo de `src/` (sin contar
  `_revisiones/` ni `estado.md`). «Gremieros» ya está en el 11 (§97) con el mismo sentido (gente
  de los Gremios de Río). Es coherente. No hay choques.
- **Canon de Páramo y Sal:** cuadra en lo grande.
  - El hierro de Yunque baja por el Páramo hacia las salinas, y Sal compra el hierro de sus
    pailas a Herrumbre (`las-ocho-sillas.md`). La ruta tiene sentido económico.
  - Lisandro, papero del Páramo, dice «sumercé», y eso es canon. Gaitán tiene la cara colorada
    «de una lluvia que muerde», y eso es Herrumbre.
  - Los frailejones están del lado del Páramo y la tierra blanca del lado de Sal.
  - La cuadra es el juego canónico.
  - El gesto de bajarle la cabeza a Lisandro cuando truena (§81) es la costumbre de
    `terrahonda.md` («Nadie de Terrahonda mira hacia arriba cuando truena»). Está muy bien usado,
    sin explicarlo.
  - La costumbre del plato encaja con `la-concordia.md`: la Orden pone la mesa «como se hace en
    las casas de arrieros con el viajero que quizá llegue». El «desde antes de la Concordia»
    (§17) no lo contradice.
- **Tres roces con el canon:**
  1. **La Tapa.** El canon dice que el cielo está siempre cubierto: «el sol se adivina, nadie ha
     visto el azul» (`hilo-conductor.md`, glosario). Choca §217, «Por el lado de Sal no había ni
     una nube», que describe cielo despejado. Choca algo menos §211, «el patio todavía estaba
     azul». El «sol del puerto» que pela las orejas (§13) se tolera, porque bajo la Tapa y en la
     altura también se quema uno (arreglo 4).
  2. **La Cuerda (§153).** «Una compañía de la Cuerda que le colgaba un nudo por mes, y que en
     seis crecidas…». En el canon es la compañía la que cuelga su cuerda y le hace un nudo por
     cada mes que no le pagan a ella, y con seis nudos queda «suelta». Una compañía no puede
     llevar seis crecidas de nudos, y el nudo no es para el arriero (arreglo 6).
  3. **La mujer que no hablaba (§149) y los trece (§79) no caben en el mismo tiempo.** Gaitán
     habla en presente («Ponen trece. Y se sientan trece, los mismos de siempre»), así que la
     Mesa sigue sentada y el relato ocurre antes de la Noche del Estruendo. Pero las mudas de los
     mercados son de después de la Noche (`terrahonda.md`). Seis crecidas antes del presente, una
     mujer muda en una tienda de salina es solo una mujer muda: el guiño apunta a algo que
     todavía no existe (arreglo 5).
- **Los guiños:** son cuatro. Los trece de la Ciudad Alta (§79), la mujer que no habla (§149), la
  Cuerda (§153) y los gremieros (§149, §153), más la costumbre del trueno, que es canon de textura
  y no cuenta como guiño.
  - **Los trece:** el mejor, y no se pasa. Está en la voz de Gaitán y es temático (la mesa de
    los mismos de siempre contra el plato del que no se sabe). Se queda.
  - **Los gremieros:** funcionales, porque se llevan las mulas en barcaza. Se quedan.
  - **La Cuerda:** funcional, porque explica por qué no juntó para las mulas, pero está mal
    usada (roce 2).
  - **La mujer muda:** sobra. Está metida a calzador en una frase que ya va cargada, no hace
    nada en la noticia y choca con la cronología. Con ella fuera, los guiños vuelven a ser
    «mínimos».
- **El encargo:**
  - **Venta de arrieros en un puerto de la raya entre dos Sillas:** sí (Páramo y Sal), con la
    raya como regla física: la talanquera, el techo y el camino «que no es de nadie».
  - **Eje:** el plato puesto, hospitalidad obligada contra cuenta pendiente. Sí, y es lo mejor
    del relato. La costumbre manda en cada gesto: Gumersindo llena el vaso con rabia pero lo
    llena, Dámasa saca el tuétano del fondo, la cobija es la peor pero es cobija, Gumersindo vela
    «mi plato» y el cobro se hace al otro lado de los palos.
  - **Sin prodigio sonoro:** se cumple. La noticia es un relato hablado, no una voz guardada.
    Los relámpagos son secos y físicos.
  - **Final que es un hecho:** sí (el vaso vaciado y vuelto a llenar).
  - **Sin personajes ni tramas del libro 1:** sí. Yunque y la Ciudad Alta solo como lugares.
  - **Extensión:** 4.577 palabras, dentro de 3.500–6.000.
- **Recursos gastados y ecos con la serie:**
  1. **El arranque es nuevo.** «La mula mejor comida del camino de recuas era una zaina coja…»
     no es «N crecidas», ni «Nombre Apellido + vida en una línea», ni diálogo.
  2. **Eco del «pariente reconocido por la mano» (07, 08).** En §87 Dámasa reconoce a Lizcano
     primero por las manos («Vio las manos, que eran manos de arriero, con las uñas negras y una
     cicatriz de cabuya en la palma») y después por el gesto del cubierto. El reconocimiento por
     el gesto aprendido es propio y bueno. El inventario de las manos lo acerca al recurso
     gastado (arreglo 9).
  3. Una **madrina** como animal clave ya estaba en el 09 (la Calandria). Aquí tiene otra
     función, que es la de prenda de la deuda. Solo lo anoto.
  4. **La deuda.** El 06 (*Fiado*) gastó «el fiado y la cuenta regresiva». Aquí la deuda no
     cuenta hacia atrás: es un «Siete» dicho una sola vez. Vale.
  5. No hay viudas, entierros, sorderas, narradora en primera persona ni nada del fondo
     agotado. Bien.
- **Cuentas de mulas:**
  - La recua prestada era de ocho mulas con su madrina (§149). Lizcano nombra siete perdidas,
    de la cola a la cabeza: Zarca, Pringosa, Bermeja, Comadreja, la otra Zarca, Cuca y Primorosa.
    Son siete, y la madrina no la jugó. Si son ocho contando la madrina, cuadra. Pero «Ocho mulas,
    dicen, buenas, con su madrina» puede leerse como ocho más la madrina, nueve (arreglo 14).
  - «Dieciséis tercios», a dos por mula, pide que la madrina también fuera cargada. Pasa.
  - «Ese plato nos costó ocho mulas» (§21) y «Ese hombre le debe ocho mulas» (§195): cuadran,
    porque hasta la mañana la casa no tiene ninguna de las ocho. Después del cabestro, «Siete»
    (§223–225), «Me debe siete mulas» (§233) y «las otras siete» (§243). Cuadra.
  - «Esa mula me salió en ocho» (§11) es una broma que se entiende al llegar a §21: la Rengua se
    come el plato que costó ocho mulas. Bien sembrado.
- **Crecidas:**
  - Dámasa entró hace 34 crecidas y no puso el plato durante nueve (§19).
  - Lizcano llegó con 14 crecidas (§181), se quedó nueve y se fue hace seis (§149). 9 + 6 = 15,
    y §87 dice «hacía quince crecidas». **Cuadra.** Hoy tiene 29: canas en las sienes a esa edad,
    con esa vida, pasan.
  - La Garbosa tiene 26 crecidas y «le cambiaron los dientes en esta casa». Cuadra.
  - Lisandro tiene 14 crecidas, la misma edad con la que llegó Lizcano. El eco es bueno y
    callado.
- **Las reglas de la costumbre, de principio a fin:**
  - Pone el plato el último que entró (§19). Al final lo pone Lizcano. Cuadra, y es el sentido
    del final.
  - El vaso lo llena el dueño de la llave (§17). Gumersindo lo hace en §107 y en §259. **Pero ver
    el arreglo 1:** el vaso tendría que estar ya lleno cuando llega Lizcano.
  - Del fondo de la olla, que es donde está la carne (§55). Dámasa lo cumple con el tuétano
    (§109).
  - No se pregunta nada hasta que el huésped voltee el vaso (§55). Se cumple en §105 y §123, y en
    §133–143 se pregunta en orden.
  - Fuego y cobija (§55). Se cumplen en §185, el rincón del fogón y la peor cobija.
  - Bajo este techo no se cobra (§55). Se cumple, extendido con gracia al cobertizo, «La mula
    estaba debajo del techo» (§177), y el cobro se hace del lado del camino (§219–221). Muy bien.
  - La noticia no se contesta (§59). Se cumple en §151 y §159. La pregunta de Lisandro la
    «contesta» Gumersindo yendo a mirar a la mula, y es el mejor corte del relato.
  - **«Al que se va del plato no se le despide» (§253)** es una regla nueva que aparece en el
    último momento, cuando el relato ya la necesita. Hay que sembrarla en la lección de §55–75 o
    quitarla (arreglo 7 y arreglo 15).
- **Quién sabe qué y cuándo:**
  - Gaitán reconoce a Lizcano al verle la cara (§93). Gumersindo también, y se calla (§89).
    Dámasa lo reconoce por el gesto (§87). Lisandro no sabe nada y hace de lector. Bien.
  - **El final no cuadra con lo que ve Dámasa (arreglo 3).** En §211 Dámasa lo mira todo («Lo
    vio doblar… Lo vio coger el plato y el vaso… lo oyó romper el hielo…»). Lizcano vuelve «con
    el plato y el vaso escurriendo. Los dejó en la mesa». «Escurriendo» dice que el vaso vuelve
    lavado y vacío. Después todos salen detrás de él, Dámasa la última, y nadie se queda en la
    casa. En §257 Dámasa encuentra el plato puesto, con el cubierto cruzado, el vaso lleno y la
    arepa encima. Si lo estaba mirando, lo vio. Si no lo vio, el texto tiene que apartarle la
    vista. La ocasión ya está: el café que «Dámasa había colado para todos» (§215).
  - §245: «Escupió en el polvo del camino, de lado.» El último sujeto es Lisandro, que se ha
    subido al palo. Se lee que escupe el muchacho (arreglo 8).
  - §253: «hasta que la ruana parda se perdió en la primera vuelta». **La ruana parda es la de
    Gaitán** (§31). La de Lizcano no tiene color. El lector ve irse a Gaitán (arreglo 2).
- **Lógica física y objetos:**
  - **Hay dos talanqueras.** La del corral y el cobertizo (§9, §167, §217) y la de la venta
    (§15, §219 y siguientes). La segunda es la raya de la costumbre. Con la misma palabra para
    las dos, el lector duda en §167 y §177 (arreglo 10).
  - **El hierro de la casa, «una U con una raya encima» (§167).** Urquijo es el apellido de
    Dámasa, que entró de fuera. La casa es de la familia de Gumersindo («la madre de Gumersindo y
    la abuela», §17), y su apellido no se dice. Una U hace pensar que la casa se llama como ella
    (arreglo 11).
  - §109, «el hueso del espinazo […], que era el único de la olla». Un puchero de espinazo
    tiene más de un hueso. Será el único que quedaba (arreglo 13).
  - §253, el fardo. En §217 Lizcano se lo carga a la Garbosa, y en §253 ya lo lleva a la
    espalda sin habérselo quitado a la mula. La cobija de §167 desaparece. Es menor.
  - §259, «rompió otra vez el hielo». Lizcano lo rompió al alba. En lo que dura la bajada al
    camino puede volver a cuajar una tela de hielo a la sombra. Pasa.
  - §143, «Para el otro lado», y después se va por Guatoque, «que era por donde había llegado»
    (§253). Se lee como cambio de plan, o como que solo subía a pagar. Funciona. No lo toco.
- **Tiempos:** la tarde y la luz última con la recua, la cena con relámpagos, la llegada después
  de raspar la olla, la noticia, la mula, la vela, la medianoche con la aguapanela y el alba con
  el café y la talanquera. Todo sin saltos. «Ese mulo no se movió en toda la noche» (§203)
  dicho a medianoche es habla y vale.
- **El final:** se entiende sin explicarse, si el lector se acuerda de §19 («El plato lo ponía
  siempre el último que había entrado a la casa») y de §181 («Nueve crecidas puso el plato
  él»).
  - Lizcano vuelve a poner el plato, a deshora y por la mañana, y con eso vuelve a ser el último
    que entró.
  - Llena él el vaso, que no le toca.
  - Gumersindo le vacía el agua y le deja el plato. Llena el vaso él, «despacio, hasta el
    borde», con las dos manos para no derramar, al revés que en §107, donde lo hizo rebosar.
  - Es un hecho y no tiene lección. El vaso pesa por el contraste con el de §107, que es lo
    mejor que tiene. Le falta una sola cosa: que «la cuchara por debajo, como ella le había
    enseñado» (§257) esté sembrada. En §87 lo que ella le enseñó fue a *descruzar* al voltear, no
    a cruzar con la cuchara debajo (arreglo 9). Con eso Dámasa reconoce la mano de Lizcano en el
    plato sin que nadie lo diga.

## Notas (1–10)

| Criterio | Nota | Comentario |
|---|---|---|
| **Global** | **8** | Una costumbre que manda más que el rencor, contada en una sola noche, con el cobro hecho al otro lado de cuatro palos. Lo bajan media docena de descuidos de coherencia (el vaso, la ruana, lo que ve Dámasa, la Tapa) que se arreglan con frases sueltas. |
| **Gancho** | **9** | La primera frase (la mula que come puchero) es de las mejores de la serie y además es la llave del título. Las secciones cierran empujando: «Pero llenaba el vaso», «salió al patio sin ruana, con la camisa». |
| Tensión sostenida | 8 | §85–163 no se puede soltar. La noche (§185–207) baja un punto, pero la sostienen la tranca y el «Velar mi plato». |
| Personajes | 8 | Gumersindo seco y exacto («Me las debe a mí», «Y yo cobro despacio»). Gaitán ruidoso y cómico. Lisandro, todo preguntas. Lizcano, formal («para servirle a usted»). Dámasa quiere algo claro (cobrarle el plato), pero tiene muy pocas líneas propias después de §23. |
| **Voz** | **9** | Propia y mantenida, con humor de camino: los escribientes que se van con un resfriado, «en las casas de arrieros se decía eso de casi todo», el idioma del Norte «con otras palabras para las cosas feas». Hay detalle que nadie más pondría: el hielo del grueso de una uña, el tuétano sacado con el mango del cuchillo. |
| Imagen | 9 | La Rengua soplando vapor por encima de los palos. El agua del vaso que rebosa y gotea en las botas que no se mueven. El cabestro alargado por encima de la talanquera. Gumersindo con la tranca entre las rodillas. El vaso vaciado en el polvo. |
| Miedo / peso | 8 | No hay nada que dé miedo y no hace falta. Pesan la mesa callada, la mano en la nuca de Lisandro y la noticia contada en tercera persona por su protagonista. |
| Giro y final | 8 | Es un hecho, inevitable y sorprendente (el plato puesto a deshora). Pierde por la frase de §253 y porque el «como ella le había enseñado» no está sembrado. |
| La línea (canon y guiños) | 7 | Los trece y la costumbre del trueno, bien. La mujer muda sobra y choca con el tiempo. La Cuerda está mal usada. La Tapa está rota en §217. |
| Coherencia | 6 | Las cuentas de mulas y crecidas están limpias. Fallan el vaso vacío (§97), la ruana parda (§253), lo que ve Dámasa (§211), el sujeto de §245, la Tapa y la regla de última hora. |
| **Naturalidad** | **8** | Casi sin tics. Se notan las negaciones en «nadie» de §151–155, el «se quedó» y la frase explicativa de §253. |

Ninguna nota de gancho, voz o naturalidad baja de 8: no obliga a reescribir ninguna parte.

## Veredicto

**Pasa con corrección.** Está al nivel del 11: comedia de trato con un fondo amargo, y una
costumbre que sostiene el relato sin que nadie la explique dos veces. Los obligatorios son de
continuidad y de canon. Se arreglan cambiando frases sueltas, sin tocar la forma.

## Peor pasaje

§253: «Al que se va del plato no se le despide, y él lo sabía mejor que todos los que estaban
allí, porque había visto irse a cientos desde esa misma talanquera, por las dos bajadas.»

Es el único sitio donde el narrador explica:
- Saca una regla nueva justo cuando la necesita.
- Le pone a Lizcano un saber que la escena ya enseña.
- Dice algo falso: Gumersindo y Dámasa llevan más de treinta crecidas viendo irse gente desde esa
  talanquera, y Lizcano solo nueve.

La frase anterior, «No miró a nadie», ya lo dice todo.

## Arreglos

**Obligatorios**

1. **[Obligatorio] El vaso tendría que estar lleno (§17, §89, §97, §107).** En §17 el vaso queda
   lleno bajo la arepa todas las tardes («levantaba la arepa, llenaba el vaso de agua del aljibe y
   volvía a taparlo»), y el final lo necesita así. Pero en §97 Lizcano «miró el vaso vacío» y en
   §89 Gumersindo va «para llenar el vaso». Propuesta, que además mejora la imagen:
   - §89: «Gumersindo se levantó con la jarra para llenar el vaso, que es lo que le tocaba» →
     «Gumersindo se levantó con la jarra para arrimarle agua nueva, que es lo que le tocaba al
     dueño cuando alguien se sentaba».
   - §97: «y después miró el vaso vacío» → «y después miró el vaso, que tenía el agua de la
     tarde».
   - §107: «Y llenó el vaso. Lo llenó despacio, […] y no paró cuando estuvo lleno» → «Y le echó
     agua. La echó despacio, con el pico de la jarra muy cerca del borde, sobre el vaso que ya
     estaba lleno, y no paró: siguió echando hasta que…».
2. **[Obligatorio] §253, «hasta que la ruana parda se perdió en la primera vuelta».** La parda
   es la de Gaitán (§31). Hay que cambiarla por «hasta que la ruana blanca de polvo se perdió en la
   primera vuelta», o por «hasta que el fardo se perdió en la primera vuelta».
3. **[Obligatorio] §211, lo que ve Dámasa.** «Volvió con el plato y el vaso escurriendo. Los
   dejó en la mesa. Después salió al cobertizo.» → «Volvió con el plato y el vaso escurriendo.
   Dámasa se volvió a soplar el rescoldo para el café, y cuando miró otra vez él ya salía al
   cobertizo.» Así el plato puesto de §257 es un hallazgo y no algo que ella vio hacer.
4. **[Obligatorio] La Tapa (§217, §211).**
   - §217: «Por el lado de Sal no había ni una nube.» → «Por el lado de Sal la Tapa estaba lisa,
     sin un relámpago.» Así también se cierra el relampagueo de §81 y §207.
   - §211: «cuando el patio todavía estaba azul» → «cuando el patio todavía estaba gris», o «del
     color de la ceniza».
5. **[Obligatorio] §149, cortar la mujer muda.** «en una tienda donde una mujer que no hablaba
   servía el guarapo y no miraba a nadie» → quitar el inciso entero y dejar: «se sentó en una
   tienda de la salina a jugar a la cuadra con dos gremieros de los que sacan la sal por la
   laguna.» Choca con el presente de los trece (§79) y sobra en los guiños.
6. **[Obligatorio] §153, la Cuerda.** «para una compañía de la Cuerda que le colgaba un nudo por
   mes, y que en seis crecidas no le alcanzó» → «para compañías de la Cuerda que pagaban cuando
   les pagaban a ellas, y que en seis crecidas no le alcanzó». Respeta el canon (el nudo es de la
   compañía sin paga, y con seis queda suelta) y es más de arriero.
7. **[Obligatorio] §253, el peor pasaje.** «No miró a nadie. Al que se va del plato no se le
   despide, y él lo sabía mejor que todos los que estaban allí, porque había visto irse a cientos
   desde esa misma talanquera, por las dos bajadas.» → «No miró a nadie.» Si se quiere conservar
   la regla, hay que sembrarla en §55–75 (arreglo 15) y aquí basta con «No miró a nadie, ni nadie
   le dijo adiós.»
8. **[Obligatorio] §245, el sujeto de «Escupió».** «y Lisandro se había subido al palo de arriba
   para ver mejor. Escupió en el polvo del camino, de lado.» → «… para ver mejor. Gaitán escupió
   en el polvo del camino, de lado.»

**Recomendados**

9. **§87 y §17, el reconocimiento por la mano y la cuchara de abajo.**
   - En §87, cortar «Vio las manos, que eran manos de arriero, con las uñas negras y una
     cicatriz de cabuya en la palma. Vio que» y empezar en «Dámasa lo vio desde el fogón. Lo vio
     dejar la arepa encima de la mesa y voltear el plato…». Así queda solo el gesto aprendido y
     se aleja del «pariente reconocido por la mano» (07, 08).
   - En §17, sembrar el detalle del final: «con la cuchara de palo y el cuchillo cruzados encima,
     la cuchara por debajo». Así el «como ella le había enseñado» de §257 cae en un sitio ya
     visto.
10. **Dos talanqueras.** Dejar «talanquera» solo para la raya de la venta (§15 y §219–253) y
    llamar al cerco del corral «las varas del corral» o «el tranquero». Cambiarlo en §9 («por
    encima de la talanquera del cobertizo»), en §167 («por encima de la talanquera») y en §217
    («por encima de la talanquera del corral»).
11. **§167, «una U con una raya encima».** Urquijo es el apellido de Dámasa, no el de la casa.
    Hay que cambiar la marca, por ejemplo «una herradura con una raya encima» o «dos rayas
    cruzadas», o darle a Gumersindo un apellido que empiece por U.
12. **§151 y §155, los silencios en «nadie».** En §151, «Nadie le contestó, porque no se podía»
    → quitar «porque no se podía», que §59 ya enseñó. En §155, cortar «Se quedó callado. Nadie
    dijo nada.» y empezar en «Gaitán tenía las dos manos encima de la mesa, cerradas, y las
    miraba».
13. **§109, «que era el único de la olla»** → «que era el único que quedaba en la olla».
14. **§149, «Ocho mulas, dicen, buenas, con su madrina»** → «Ocho mulas, dicen, buenas, contando
    la madrina». Así no se leen nueve.
15. **Sembrar la despedida en la lección de Gaitán (§71–75).** Si se quiere la regla de §253,
    que salga como la pregunta número cinco de Lisandro: «—¿Y cuando se va? —No se le despide.»
    Rima con el «Cuatro es una recua» y se cobra sola en la talanquera.
16. **§253, el fardo:** «Lizcano se acomodó el fardo, que ya no tenía mula, en la espalda» →
    «Lizcano le bajó el fardo a la Garbosa y se lo acomodó en la espalda». Y que la cobija de
    §167 vaya en el fardo o se quede en la venta (si se queda, mejor: no hace falta decirlo).
17. **Dámasa después de §23.** Es la dueña del agravio («la dejó a ella con el plato», §181) y
    casi no habla en voz alta. Una sola línea suya en la talanquera o en la medianoche, seca y de
    ella, la igualaría a los hombres. Por ejemplo, en §203–205, después de «Ese mulo no se movió
    en toda la noche»: «—Ninguno de los dos —dijo ella.» Se perdería la duda de §205, así que
    solo si se quita esa línea.
18. **README:** añadir a los lugares inventados la Tiritona, la cuesta de Chuscal y las salinas
    de Guatoque. Añadir a los recursos gastados el plato puesto para el que llegue, la noticia
    del camino contada por su protagonista y la deuda cobrada al otro lado de la talanquera.
    Anotar que la Concordia ya ata esta costumbre a la Orden de la Mesa Puesta, así que no se
    puede volver a usar como eje.
