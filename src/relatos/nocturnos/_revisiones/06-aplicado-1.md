# Aplicado 1: «Fiado» (revisión 1)

Ediciones quirúrgicas sobre `06-fiado.md`. No se tocaron la trama, la voz, la cuenta de bollos
(23 → 17 → 12 → 5 → 1 → fiado) ni el final. Front-matter: `estado: borrador`.

## Obligatorios

1. **La muda (§147) y peor pasaje.** Quité la muda entera: el gesto de la garganta, la paráfrasis
   de la biblia y los tres «nadie». En su lugar puse un objeto del barrio que ya existía en el
   relato, y la voz pasa de largo por el sitio donde Aminta vendía lo último:
   «Debajo del alero, en el único pedazo seco, estaba el fogón de la fritanga de la seño Celsa,
   frío, tapado con un costal. La voz pasó por la esquina del almendro, donde Aminta se paraba todas
   las mañanas a vender lo último, y no se paró.»
2. **«Cuando truena no se mira para arriba, y ella no miró.»** Borrada. El párrafo termina en «…y no
   los levantó.».
3. **Horarios.** Seguí la segunda opción de la revisión, que además cuadra con §15 («lo gritaba ahí
   para que la niña se fuera levantando»):
   - §35: «dormía hasta las dos de la mañana derechito».
   - §45 (partido en dos frases): «Ninfa tenía ahora trece crecidas y para ver las rayas se tenía
     que poner en cuclillas. Molía el maíz con su mamá a las dos de la mañana, en el molino de mano
     atornillado a la mesa, y después se volvía al petate hasta que la levantaba el primer grito, el
     de la puerta.»
   - §77: «se despertó con él, como se despertaba todos los días después de moler, con la voz de
     barriga pegada a la madera de afuera, y alcanzó a sentarse y a buscar con el pie la chancleta
     antes de acordarse de que esa madrugada no había molido nadie y de que esa voz no podía estar
     en la puerta.»
   - §213: «…como respiraba en los años en que dormía derechito hasta las dos.»
4. **Carbón.** «un polvito de carbón de nueve crecidas que no se había ido.» (El «trece crecidas»
   del carraspeo, §141, se deja: es la edad de Ninfa y está bien.)
5. **Sixta → Celsa.** `grep -rn -i "cels" src/` solo da la revisión y `estado.md` (meta). Busqué
   también variantes cercanas (Celso, Celia, Celeste, Elsa, Marcel-): solo sale «Marcelina» en el
   relato 04, que no se confunde. Cambiadas las 12 apariciones; Sixta queda en 0.
6. **La fritanguera explica la regla (§105).** Queda solo el nombre, en su boca: «—Eso es venta
   abierta, mija —dijo la seño Celsa.», y sigue «—¿Y si nadie compra?».

## Recomendables

7. **Primera línea.** «…sin haberlos vendido todos, los salió a vender su voz, sola.»
8. **Cursiva de §183.** Borrada. El plan de Ninfa se entiende en «Uno fiado».
9. **Epidemias.** «No le había dado en ninguna, ni en la de hacía cinco crecidas, cuando Ninfa
   tenía ocho y se murió media calle…»
10. **Cuenta de días.** «En la noche del quinto día» → «A la noche siguiente no se acostó.».
    También cambié «Al día siguiente el blanco de los ojos…» por «Y el blanco de los ojos de Aminta
    amaneció amarillo.», porque ese «al día siguiente» volvía a abrir el hueco de una madrugada sin
    venta. Ahora son cuatro madrugadas seguidas de venta (6, 5, 7, 4) y la quinta es la del fiado,
    como en la historia de la Dorila.
11. **Tabaco.** «fumaba con la brasa adentro de la boca, como las viejas de antes, y hablaba con el
    cigarro dentro…»
12. **Eco del libro 1.** «En el barrio se sabía por la voz cuánto faltaba y quién iba a llegar
    tarde.»
13. **Tobías.** «—Mija, seis llorando de hambre en la oscuridad, y eso pasando por la calle.
    Calientico.»
14. **Anáfora.** «Ninfa pensó en comérselo, o en tirarlo al manglar con las tijeretas.»
15. **Muletillas.**
    - «igual que»: de 6 a 2 (quedan §51, la marea, y §129, el vidrio). §77 y §213 pasan a «como»;
      §139 queda en «como contaba los cuartillos y los bollos».
    - «nadie»: de 10 a 7 (fuera los tres de la muda).
    - «rato»: de 7 a 3. En §91 queda «Después sonó otro. Contó seis, separados, con su tiempo entre
      uno y otro, el de ir caminando de una casa de piedrita a la siguiente.». En §213 lo cambié por
      algo que se mide: «pasándose el bollo de una mano a la otra hasta que lo pudo aguantar en una
      sola».
    - «todavía»: de 7 a 6 (fuera el doble de §155). «despacio»: de 6 a 5, porque la frase de la
      muda se fue con ella. No toqué los demás porque cada uno está en un sitio distinto y no se oyen.
16. **«como si» (§65).** «que se paseaba por las calles a la hora que le daba la gana.» Descarté la
    propuesta «con su tabaco igual que en tiempo de goletas» porque añadía otro «igual que» y repetía
    el tabaco una línea antes de «fumaba». «como si» queda en 0.
17. **«ancha, de barriga» (§77).** Lo acorté como proponía la revisión: «con la voz de barriga pegada
    a la madera de afuera».

## Mediciones (prosa sin front-matter)

- `wc -w`: 5.293 palabras.
- Prohibidas (ajedrez, jaque, tablero, peón, hechicero, hechizo, conjuro, magia, portal, dimensión,
  plano astral, pensante, Dios, santo, iglesia, misa, demonio): 0.
- «como si»: 0. «muda»: 0. «Sixta»: 0.
