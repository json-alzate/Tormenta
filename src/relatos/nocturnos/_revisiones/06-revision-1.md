# Revisión 1 — «Fiado» (borrador del 2026-10-23, 5.445 palabras con front-matter)

Los números con § son líneas de `06-fiado.md`.

**Comprobaciones.**

- **Palabras prohibidas:** ninguna. Busqué también Dios, santo, iglesia, misa, demonio, mate,
  tablas, torre, dama y mágico. No sale ni siquiera un falso positivo («tablones» no cuenta).
- **Nombres propios** (`grep -rn -i` en `src/`, sin contar este relato): Aminta, Galván, Puello,
  Ninfa, Dorila, Tobías, Marimón, Otero, Toño y callejón del Tamarindo dan 0. El Remiendo solo
  sale en `estado.md` (el registro de este borrador) y como sustantivo común en `01-revision-2.md`:
  vale. **Sixta** es variante cercana de **Sixto**, el menor de los Ramírez del nocturno 03
  (`03-toque-en-seco.md:221`). Ver problema 5. La Tapa, el cuartillo, la goleta de la sal y la Costa
  son del mundo: valen.
- **Sintonía con la Costa:** `terrahonda.md` dice de Puerto Candela «llueven pájaros… la fiebre
  amarilla vuelve cada cinco». El relato usa las dos cosas (las tijeretas y la fiebre que «volvía
  cada cinco crecidas») y las convierte en barrio pobre, no en corte. Bien. Las crecidas, la seca y
  el agua están bien usadas. El habla (seño, mija, pelao, calientico, bollo e' yuca, usted) se
  mantiene igual de principio a fin.
- **Recursos gastados:** no hay sorderas, ni viudas (Aminta fue abandonada), ni entierros (a la
  Dorila se le nombra la muerte, no el entierro), ni susurro a un dormido, ni narradora vieja, ni
  caracola, campana, pértiga, sortija, buzos o naufragios. *Como tú digas* y *Como ustedes digan*
  no salen. Solo repite un objeto: la ponchera en la cabeza sobre «rodete de trapo» ya estaba en el
  02 (§103 de ese relato). No está en la lista y no hace falta cambiarlo, pero conviene anotarlo.
- **Guiños al libro 1:** son dos, y los dos van más allá del guiño mínimo (problemas 1 y 2).
  Además hay un eco de frase con el cap. 10 (problema 12).
- **La cuenta de bollos cuadra:** 40 − 17 vendidos el día que cae = 23 → 6 cuartillos = 17 (los
  cuenta Ninfa) → 5 = 12 → 7 = 5 (no se dice, pero se deduce) → 4 = 1 → fiado = 0. Son 22
  cuartillos y un fiado, total 23. La regla del pregón (el *quedan*, el *se acabó*, la piedrita) y
  la del fiado («un día con un fiado es un día que no cierra») se plantean pronto y se cumplen en
  el final sin trampa.
- **Tics:** «como si» ×1 (§65). Ningún «no era X, sino Y» de verdad. Las tríadas son pocas y casi
  todas van en boca de alguien. Lo que se repite son los símiles con «igual que» (×6), «nadie»
  (×10, tres en una sola frase en §147), «rato» (×7), «despacio» (×6) y «todavía» (×7).

## 1. Notas

| Criterio | Nota |
|---|---|
| Gancho | 8 |
| Voz / personajes | 9 |
| Naturalidad | 8 |
| Sensorial | 9 |
| Estructura y ritmo | 8 |
| Final | 9 |
| Sintonía con Terrahonda | 8 |
| **Global** | **8** |

Es el mejor mecanismo de los seis nocturnos: el fiado como ley de la casa, la voz que sale a
terminar la venta y la cuenta regresiva que el lector va contando con Ninfa. Le quitan puntos dos
guiños al libro 1 que se pasan de la raya, dos explicaciones de reglas que el texto ya había
enseñado y tres incoherencias pequeñas de horario y de edad.

## 2. Peor pasaje

> Debajo del alero, en el único pedazo seco, había una de las mudas, de las que se sientan en todos
> los mercados desde hace tiempo y a las que nadie mira, barriendo con una escoba de palma un piso
> que nadie iba a pisar, porque en la fiebre nadie se acordaba de mandarla a otro sitio.

(§147; comprobado con `grep -F`.) El narrador, que en todo el relato habla como alguien del
barrio, se pone de pronto a parafrasear la biblia («desde la crecida 3 las mudas están en todos los
mercados… Nadie las mira»). Mete tres «nadie» en una sola frase. Y en la siguiente la muda se lleva
la mano a la garganta al pasar una voz suelta, sin dueña. Eso ya no es un guiño: le dice al lector
que las voces de las mudas andan por ahí y que una voz se puede despegar de su dueña, que es justo
el terreno del Silencio y del Arriendo.

## 3. Problemas

### Obligatorios

1. **La muda roza la trama** (§147). Lo que sobra es el gesto: «se puso la mano abierta en la
   garganta, plana, y se la dejó ahí todo el rato que duró el pregón pasando, y no la quitó hasta
   que se perdió.». La explicación de la frase anterior también sobra («de las que se sientan en
   todos los mercados desde hace tiempo y a las que nadie mira»). *Propuesta:* dejar a la muda como
   una figura más del mercado vacío y quitarle el gesto. Por ejemplo: «Debajo del alero, en el único
   pedazo seco, una muda barría con una escoba de palma un piso que nadie iba a pisar. Cuando la voz
   pasó por el frente, dejó de barrer y la siguió con la cabeza hasta que se perdió.». O quitarla
   del todo: la escena funciona igual con el mercado encadenado y el almendro.
2. **«Cuando truena no se mira para arriba, y ella no miró.»** (§191). Sobra por dos razones. La
   frase anterior ya dice lo mismo («Ninfa tenía los ojos en el polvo de la calle, entre sus pies, y
   no los levantó»). Y además enuncia como regla una costumbre que en la biblia es «un dato del
   sistema mágico disfrazado de folclore», y la aplica a algo que no es un trueno. Así le dice al
   lector que lo que tiene encima es de la misma familia que lo que baja cuando truena. Encima es un
   cierre-sentencia. *Propuesta:* borrarla entera. «…y no los levantó.» basta.
3. **El horario de la casa no cuadra** (§35, §45, §77, §213). Aminta «dormía hasta las tres de la
   mañana derechito», pero Ninfa «molía el maíz con su mamá desde las dos de la mañana». Y si Ninfa
   muele con ella desde las dos, no puede despertarse con el pregón «igual que se había despertado
   toda la vida» para buscar la chancleta «para ir a moler»: el maíz se muele antes de que salga la
   ponchera, no después. *Propuesta:* cambiar «hasta las tres» por «hasta las dos» en §35 y en §213
   («en que dormía derechito hasta las dos»). En §77, que el reflejo sea el de levantarse a moler a
   las dos y que el pregón la sorprenda después: «…y alcanzó a sentarse y a buscar con el pie la
   chancleta antes de acordarse de que esa noche no había molido nadie y de que esa voz no podía
   estar en la puerta». Otra opción: quitar «igual que se había despertado toda la vida» y dejar que
   Ninfa, después de moler, volviera siempre al petate hasta que oía el primer grito (y decirlo una
   vez en §45).
4. **«un polvito de carbón de trece crecidas»** (§181). Las rayas se hicieron cuando Ninfa tenía
   cuatro, así que el carbón tiene nueve. *Propuesta:* «un polvito de carbón de nueve crecidas que
   no se había ido».
5. **Sixta se parece demasiado a Sixto** (nocturno 03, «Sixto, el menor de los Ramírez»). Los
   nocturnos se van a leer juntos y el nombre salta. *Propuesta:* **Celsa** Puello (0 resultados con
   `grep -rn -i "cels" src/`). Otras opciones comprobadas: Dionisia (0) y Felipa (0). Hay que cambiar
   las doce líneas donde sale.
6. **La seño Sixta explica la regla después de haberla contado** (§105). La historia de la Dorila
   (§103) ya lo dice todo: vendió en cuatro madrugadas, en la quinta gritó el *se acabó* «y la
   Dorila se acabó en la hamaca a la misma hora». Justo después viene la explicación en limpio:
   «—Eso es la venta abierta —dijo la seño Sixta—. Lo que no se vende el día que uno cae, la voz sale
   a venderlo. Y cuando vende lo último, se va a la casa. Y la que está en la hamaca se va con
   ella.». Es diálogo que informa en vez de pelear, y explica el sistema. *Propuesta:* dejar solo
   «—Eso es venta abierta, mija —dijo la seño Sixta.» (el nombre del fenómeno, en su boca, sin el
   mecanismo) y pasar directamente a «—¿Y si nadie compra?».

### Recomendables

7. **La primera línea tropieza.** «…y la única vez que volvió a su casa sin haberlos vendido todos
   los tuvo que salir a vender su voz sola.» El lector toma a Aminta como sujeto de «tuvo» y tiene
   que volver atrás. *Propuesta:* «…y la única vez que volvió a su casa sin haberlos vendido todos,
   los salió a vender su voz, sola.» o «…la que tuvo que salir a venderlos fue su voz, sola.».
8. **La cursiva de §183 sobra:** «*El fiado no se acaba de vender nunca.*». Las diecinueve rayas y
   el dedo con polvo de carbón ya hacen el trabajo, y la regla se dijo dos veces en §33–35. Si se
   quita, el lector entiende el plan de Ninfa en el momento en que dice «Uno fiado», que es donde
   tiene que entenderlo. *Propuesta:* borrar la línea.
9. **Las epidemias no cuadran con «cada cinco».** «No le había dado nunca, ni en la de su infancia
   ni en la de hacía cinco crecidas» da a entender que Aminta ha visto dos, y con veintidós crecidas
   de venta ha visto por lo menos cinco. *Propuesta:* «No le había dado en ninguna, ni en la de hacía
   cinco crecidas, cuando Ninfa tenía ocho…».
10. **Falta una madrugada** (§135–141). «Esa madrugada la voz vendió cinco» es la del cuarto día.
    Luego viene «Al día siguiente…» y «En la noche del quinto día no se acostó». Queda en el aire si
    hubo una madrugada sin venta. *Propuesta:* cambiar «En la noche del quinto día» por «A la noche
    siguiente». Así las madrugadas van seguidas y quedan cuatro de venta antes del final, como en la
    historia de la Dorila.
11. **El tabaco se explica:** «a la manera de las viejas de antes, que es para que el tabaco dure y
    el viento no se lo coma» (§65). El remate de §187 («con la brasa para afuera, porque para adentro
    no sabía») funciona sin esa explicación. *Propuesta:* «fumaba con la brasa adentro de la boca,
    como las viejas de antes, y hablaba con el cigarro dentro…».
12. **Eco del libro 1.** «Así el barrio entero sabía cuánto faltaba y quién iba a llegar tarde.»
    (§17) suena igual que el cap. 10: «y así el puerto entero sabía, sin pregonero, cuántas noches
    faltaban». Además, aquel también es una cuenta regresiva pública en un puerto. *Propuesta:* «En
    el barrio se sabía por la voz cuánto faltaba y quién iba a llegar tarde.».
13. **Tobías se explica el dolor** (§161). «Mija, usted no sabe lo que es estar acostado oyendo
    llorar a seis de hambre y oír eso pasar por la calle. Calientico. Usted no sabe.» El «Calientico»
    es lo bueno de la frase, y el doble «usted no sabe» la vuelve discurso. *Propuesta:* «Mija, seis
    llorando de hambre en la oscuridad, y eso pasando por la calle. Calientico.».
14. **Anáfora mecánica:** «Ninfa pensó en comérselo. Pensó en tirarlo al manglar con las tijeretas,
    o en echarlo al fogón.» (§177). Es el mismo tic que se marcó en el 04. *Propuesta:* «Ninfa pensó
    en comérselo, o en tirarlo al manglar con las tijeretas.».
15. **Muletillas repetidas.** Los seis «igual que» hacen de símil (§51, §77, §129, §139 ×2,
    §213); dejar dos. «Nadie» sale ×10: con quitar los tres de §147 (problema 1) ya se arregla casi
    todo. Hay siete «rato» (§91 ×2, §133, §147, §187, §207, §213); cambiar dos por algo que se pueda
    medir, como ya hace bien «el tiempo de ir caminando de una casa de piedrita a la siguiente».
    «Despacio» ×6.
16. **El único «como si» es el más genérico:** «que se paseaba por las calles como si no pasara
    nada» (§65). *Propuesta:* algo de ella: «que se paseaba por las calles con su tabaco igual que
    en tiempo de goletas». O cortar en «por las calles».
17. **«Voz de barriga, ancha» se repite casi igual** (§17 y §77, «ancha, de barriga»). Si es eco a
    propósito, que sea más corto en §77: «con la voz de barriga pegada a la madera de afuera».

## 4. Lo que funciona

- La regla del fiado se planta como rasgo de carácter («El fiado no se acaba de vender nunca, y yo
  tengo que dormir») y se cobra en el clímax sin que nadie la recuerde en voz alta (una vez quitada
  la cursiva). Las rayas sin encalar en el marco son el mejor objeto-alma de los nocturnos.
- La cuenta regresiva: el *quedan* que se quiebra en la punta, los cuartillos que suenan debajo de
  la almohada y el lector contando con Ninfa. Todos los números cuadran.
- Imágenes que no se olvidan: las tijeretas muertas «con un golpe blando de mango maduro»; las gotas
  del agua de la olla que echan vapor en el polvo; la piedra de los de piedrita que se oye en sueños;
  la medialuna rosada en la totuma; Toño lamiendo la hoja de bijao vacía; el carraspeo *hm* que
  Ninfa «había oído trece crecidas sin saber que lo oía».
- Tobías Marimón: «Llegan como los hacía ella el primer año, que después le fueron saliendo más
  chiquitos y yo nunca le dije nada.» Política de barrio sin buenos ni malos, con comida y hambre de
  por medio. El arroz y el queso que desaparecen del bote, sin comentario.
- Las Otero con sus dos piedras, y el humor negro sin subrayar de «Las demás dijeron que sí… y ella
  no supo creerles», que se cobra con las hojas abiertas en esas mismas puertas.
- El final es un hecho y tiene gracia: la raya nueva a la altura de una niña de cuatro crecidas, el
  bollo caliente en una ventana donde nunca hubo piedra, «¿Quién se está comiendo lo mío?» (que
  repite el «¿Quién está vendiendo lo mío?» del tercer día) y «Ninfa tenía la boca llena.». No hay
  lección. La deuda queda abierta, y el lector sabe que Aminta ya no va a dormir derechito.

## 5. Veredicto

**Pasa con corrección.** Ninguna nota baja de 8, así que no hace falta reescribir ninguna parte.
Los seis obligatorios son cambios puntuales y no tocan la estructura: quitarle a la muda el gesto
de la garganta y la paráfrasis de la biblia (1), borrar la frase del trueno (2), arreglar el horario
de la molienda (3), cambiar «trece» por «nueve» (4), cambiar Sixta por Celsa (5) y reducir la
explicación de la venta abierta a su nombre (6). Con eso y la primera línea limpia (7), el relato
debería pasar de 8 en la segunda revisión.
