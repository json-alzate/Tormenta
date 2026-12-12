# Revisión 1: «Con una seca de atraso» (borrador del 2026-10-24, 4.790 palabras)

## Comprobaciones

- **Palabras prohibidas:** ninguna. Busqué ajedrez, jaque, tablero, peón, hechicero, hechizo,
  conjuro, magia, portal, dimensión, plano astral, pensante, Dios, santo, iglesia, misa, mate,
  tablas, demonio, alfil, torre y dama. Tampoco sale «camisa», así que no hay falso positivo.
  No aparecen *Como tú digas* ni *Como ustedes digan*.
- **Nombres (`grep -rn` en `src/`, sin contar `_revisiones/` ni `estado.md`):**
  - **Remigio** choca con **Nana Remigia**, la comadre de Leocadia: cap. 01 (l. 158),
    `datos-fijos.md` (l. 67) y `personajes/leocadia-arce.md` (l. 56, 61, 63, 96). Obligatorio.
  - **Pancracio** choca con **Pancracia** del nocturno 10, que sale en casi todas sus escenas
    (l. 15, 25, 51, 59, 75…). Obligatorio.
  - **Bernarda** se parece a **Bernardino** (epub, `relatos/02-lo-que-se-lleva-el-agua.md`,
    l. 265). Es una figura de paso en otro libro, así que puede quedarse.
  - **Tocadero** se parece mucho a **Tostadero**, la capital de Sierra Verde (13 apariciones en la
    biblia). Recomendable (problema 9).
  - Solo aparecen en este relato: Justa, Saravia, Lucero, Cupertino, Godoy, Urbano, Oropesa,
    la Calandria, el Rosillo, Pozo Ancho, la Tapera y el Bajo.
- **Oriente (`las-ocho-sillas.md` §5):** está todo sin calcar la ficha. Viento continuo, pasto
  hasta el estribo, quemas, bosta, tasajo, «aquí se toca», coplas, *compa*, las palabras de
  caballo («buena de boca»), las vocales estiradas y los jinetes que se van con quien pague. La
  comadre Ursulina asoma sin nombre en las «cantoras de oficio». El voseo y el *Ña* le dan una
  habla propia que no tiene ninguna otra Silla.
- **Recursos gastados (README):** no hay sorderas, viudas, consejo susurrado a un dormido,
  narradora vieja, niña de trece crecidas, recaudador ni pariente reconocido por la mano. Sí hay
  parentescos con dos de los últimos. Del **06** viene la voz que suena sin su dueña, que aquí
  además aparece en la primera frase. Del **08** viene la *contesta*, un intercambio de llamada y
  respuesta que termina con una mujer que suelta en público un sonido que hace de nombre.
  También se parece la frase «La voz se fue para arriba, derecha» al cierre del 08: «una sola
  nota que subía y se quedaba arriba». Ver problemas 5 y 12.
- **Primera frase:** usa el molde de la colección: «Nombre Apellido + pretérito + edad o
  tiempo + “, y” + el prodigio». Es el del 01 («Celedonio Arrieta cruzó gente… durante cincuenta
  y una crecidas…, y…») y el del 06 («Aminta Galván vendió bollos… durante veintidós
  crecidas…, y… su voz, sola»), y el 03 lo hace con el sujeto pospuesto. Ver problema 5.
- **Métrica de las coplas:** las conté todas. Siete son octosílabos exactos con rima asonante en
  los pares. La de Remigio cojea justo donde el texto dice que cojea: 9 sílabas en el primer
  verso y 7 en el último. La copla del pueblo «con una sílaba de más» también cuadra (sin la «o»
  inicial queda en 9). Las coplas suenan a copla: tienen doble sentido, picardía y remate.
- **Tics:** «como si» ×1. «No era X, sino Y» ×0. No se nombran emociones con fórmulas de manual.
  Lo que hay son explicaciones del narrador, tres cierres en sentencia y alguna repetición de
  frase (problemas 6, 10 y 11).

## 1. Notas

| Criterio | Nota |
|---|---|
| Gancho | 7 |
| Voz / personajes | 9 |
| Naturalidad | 8 |
| Sensorial | 9 |
| Estructura y ritmo | 7 |
| Final | 8 |
| Sintonía con Terrahonda | 9 |
| **Global** | **8** |

El gancho baja a 7 por el arranque. La frase en sí es buena, pero es la tercera vez que la
colección abre igual y además usa el motivo de la primera frase del 06. Los cierres de sección,
en cambio, empujan muy bien («Allá había que ir a buscarlos.», «A la seca siguiente lo supo todo
el mundo.», «Ella la oyó sola.»). La estructura baja a 7 por la sección de las cuatro secas, que
no se puede reconstruir (problema 4), y por la del fuego, que mete ocho sucesos en seis párrafos.

## 2. Peor pasaje

> haciendo la cuenta que no era de sílabas: los ocho días, la Tapera a dos, la pierna hinchada como una bota, los labios partidos. Tres días de ida con costillas de vaca en la pierna. Tres de vuelta. Una copla que se había cruzado con la suya en el aire sin tocarla, cantada en el mismo Bajo con pocas semanas de diferencia, por un hombre que no había oído nada de lo que ella iba a decir y que lo sabía igual, porque conocía a las yeguas.

Es el clímax y el narrador explica lo que la copla acaba de mostrar. *Conozco yegua preñada /
por la manera de andar* ya dice que él lo sabía y cómo lo sabía. La última frase lo repite y
además se equivoca de tiempo: Justa cantó la suya **antes** («Salió a campear lo que quedaba…»
y él sale «A fines de la seca»), así que él no pudo oír lo que ella **había** dicho, no lo que
«iba a decir». «La cuenta que no era de sílabas» queda ingeniosa justo en el momento en que el
lector quiere la cuenta desnuda. La cuenta en sí («los ocho días, la Tapera a dos… Tres de
vuelta.») es buena y se queda.

## 3. Problemas

### Obligatorios

1. **Remigio choca con Nana Remigia** (cap. 01, `datos-fijos.md`, ficha de Leocadia). Aparece 23
   veces en el relato. *Propuesta:* **Filemón Lucero** (0 apariciones en `src/`). Alternativa:
   **Belisario** (0). No uséis Saturnino, Anselmo, Casimiro ni Ponciano, que están en el libro 1,
   ni Liborio, que está en el 08. Celestino está libre, pero rima en *-ino* con Cupertino.
2. **Pancracio choca con la Pancracia del 10.** *Propuesta:* **el Atanasio** (0 apariciones). Al
   cambiarlo, unificad el artículo: ahora alterna «el Pancracio» (l. 21, 68, 167, 200, 208, 210,
   216) con «Pancracio» a secas (l. 76, 103). Mejor siempre «el Atanasio». Libres también:
   Policarpo y Leandro.
3. **«Siete secas sin cría» en el año del fuego.** El texto dice: «Siete secas sin cría y ahora
   esto, en el año del fuego». En la primera seca llevaban «siete secas casados». El fuego llega
   por lo menos seis secas después (la del primer canto, la del eco, la respuesta, las «cuatro
   secas» y la del fuego), así que serían trece o más. *Propuesta:* «Trece secas sin cría y
   ahora esto», o mejor algo sin número: «Tantas secas sin cría y ahora esto».
4. **La cronología de las «cuatro secas» no cuadra y el «ese día» no tiene referente.** La copla
   de los ronquidos se deja «Esa misma seca, después de oírlo» (la respuesta del mar). Pero en la
   seca del fuego la Tapa suelta «lo de la seca anterior… y la de ella sobre los ronquidos». Por
   tanto el mar se oyó en la seca anterior al fuego. Entonces Urbano, los once, «medio Pozo
   Ancho», el herrero, el pacto y la costumbre de que «Los mozos aprendieron a quedarse en el
   borde» tienen que caber en las mismas cuatro secas, y la respuesta del mar se habría oído
   delante de medio pueblo. No cabe, y el lector no lo puede reconstruir. Encima, «La última de
   esas cuatro secas fue la que él dejó ese día:» no se entiende. *Propuesta:* poner el pueblo
   **antes** del mar en el orden de los hechos y decirlo. Por ejemplo, «Así se hablaron seis
   secas»: primero la parte del pueblo, el pacto y los mozos en el borde, y después el mar y los
   ronquidos, que quedan en la última seca antes del fuego. Cambiar la frase por «En la última de
   esas secas él dejó esta:». Basta con mover el párrafo del mar detrás del pacto.
5. **El arranque repite el molde de la colección** (nota de gancho 7, así que hay que reescribir
   el arranque). Dice: «Justa Saravia cantó la primera copla de su cosecha a los treinta años»,
   con el mismo molde que el 01 y el 06, y como el 06 abre con una voz que suena sin su dueña.
   Además, contar ya el mecanismo («la oyeron a la seca siguiente… con la voz de ella») le quita
   todo el suspense al «Esperó el eco. No hubo eco.». *Propuesta:* abrir con la petición de
   mano, que ya está escrita y es el mejor retrato del relato: «Cuando [Filemón] Lucero fue a
   pedirla, le dijo al padre de Justa que era buena de boca y que no se espantaba con el fuego,
   y el padre lo entendió perfectamente y le sirvió caña.». Otra opción es abrir con el «—Aquí se
   tocaaa, compa.» y la Tapa baja. En los dos casos el mecanismo se descubre en el Bajo, a la
   vez que Justa. Si el autor quiere mantener la frase al estilo de García Márquez, como mínimo
   que no empiece con nombre y apellido ni use «, y la oyeron…».

### Recomendables

6. **Peor pasaje (citado arriba).** *Propuesta:* dejar «…se quedó con la boca abierta debajo
   del pañuelo, contando: los ocho días, la Tapera a dos, la pierna hinchada como una bota, los
   labios partidos. Tres días de ida con costillas de vaca en la pierna. Tres de vuelta.» y
   quitar entera la frase «Una copla que se había cruzado…». Si se queda algo, cambiar «iba a
   decir» por «había dicho».
7. **La regla de la Tapa se explica tres veces y la tercera la contradice.** Primero va en la
   primera frase. Luego la dice Ña Bernarda: «Lo que oye lo guarda una crecida entera, y a la
   otra seca se lo echa encima al primero que se pare debajo.». Al final vuelve con «y que la
   Tapa estaba llena de lo que se había dicho debajo en trescientas crecidas, y que lo que nadie
   había ido a escuchar seguía allá arriba, esperando». Esto último choca con la regla: si se
   suelta a la seca siguiente y cada seca bajan los campeadores, nada se queda esperando.
   *Propuesta:* dejar a Bernarda con «La Tapa allá está bajita y tiene oreja de potro.», que
   basta y es mejor. En la segunda intervención, quitar «y que lo que nadie había ido a escuchar
   seguía allá arriba, esperando» (el guiño de las trescientas crecidas puede quedarse). Si se
   arregla el arranque (5), el lector descubre la regla en el Bajo.
8. **Dos señales de las partidas de Pensantes en un nocturno que no lo es.** Son «la misma de
   cuando de niña tiraba piedras al jagüel y no las oía caer» (lo que cae no se oye caer, y además
   repite la piedra contra la niebla del relato 02 del epub) y «que nadie había caminado, porque
   no había para qué» (lo que nadie mira está flojo). Juntas en un mismo relato invitan a leerlo
   como partida. *Propuesta:* para la primera, un recuerdo de la marca, por ejemplo «la misma de
   cuando de niña gritaba en el jagüel vacío y no le volvía nada». Para la segunda, «una tierra
   pelada y sin color donde no comían ni los caballos».
9. **Tocadero / Tostadero.** Están a una letra de distancia, y Tostadero es capital de Silla.
   El relato además usa dos nombres para un mismo sitio («el Tocadero» y «el Bajo»).
   *Propuesta:* usar solo **el Bajo** (tres cambios: «no paraban hasta el Bajo», «al Bajo se iba
   a campear»), que es el nombre que el lector ya tiene.
10. **Sentencias al cierre de párrafo.** Son estas: «De eso no se hablaba en el rancho. De eso, ni
    de lo demás.» (vale, es la voz), «Pensaba en las cosas que puede decir un hombre callado
    cuando por fin habla, que son siempre las peores», «No les hizo falta.» y «Fue todo.».
    *Propuesta:* quitar «No les hizo falta.», que explica la emoción que ya mostró el silencio, y
    cortar «que son siempre las peores».
11. **Repeticiones de frase.** «La voz se fue para arriba, derecha» (l. 50) y «La voz se fue
    derecha para arriba» (l. 112). «estirando las vocales» / «estiraba» / «vocales más largas»
    salen 4 veces. «un rato largo» 3 veces. «igual que» 5 veces, dos de ellas en símil («igual
    que el pelo de un viejo», «igual que un cuero»). En la l. 68 se apilan tres imágenes: «tenía
    un temblor de cosa que ha estado mucho tiempo guardada y se estira, como si la Tapa la
    hubiera tenido un año entero tendida al sol igual que un cuero». *Propuesta:* quedarse con el
    cuero estirado al sol y quitar el «temblor de cosa…». Cambiar la segunda «La voz se fue…» por
    otra cosa (también roza el final del 08). Quitar una de las vocales estiradas: la de la l. 43
    sobra, porque la del final tiene que llegar con fuerza.
12. **Distancias imposibles.** Los mozos se quedan «a una legua, donde soplaba el viento» y la
    pregunta de Justa es «si a una legua y sin viento se oye una copla». Pero en la seca del eco
    Justa está en el borde y ve a Remigio en el medio: «Lo vio mover la boca. No oyó nada.». A una
    legua no se ve una boca. *Propuesta:* que lo vea «sacarse el sombrero, quedarse quieto, y
    nada más», o acortar la distancia del borde a «doscientos pasos».
13. **La Calandria cambia de función.** En la primera seca es «la madrina de la tropilla grande»
    y está en el Bajo con la caballada que huyó del fuego. En la segunda «La Calandria entró
    primero», o sea que llega con ellos, delante de la remuda. Al final Justa la ensilla.
    *Propuesta:* una frase puente al traerla de tiro («Desde esa seca la Calandria fue la madrina
    de la remuda»). O que en la primera seca sea ya la madrina de su remuda, que se alza hacia la
    tierra pelada.
14. **«Pagadas por adelantado» contra «cobrar el resto de la plata».** Si es una mentira de
    Remigio para ir al Bajo, que Justa lo note en la cuenta final: «la Tapera a dos, la plata ya
    cobrada». Así la contradicción es una pista y no un descuido. Aclarar también en media frase
    por qué paga él la deuda de sal del pueblo («que Pozo Ancho le había comprado a cuenta» →
    «que Remigio, como capataz, había firmado a cuenta»).
15. **Años y crecidas mezclados.** «a los treinta años» y «un año largo» conviven con «doce
    crecidas más» y «ochenta crecidas». Otros nocturnos usan «años», pero aquí la mezcla está en
    la misma página. *Propuesta:* «a las treinta crecidas» en la apertura, si se mantiene.
16. **Rimas.** Seis de las ocho coplas riman en *a* aguda, y «mirar» se repite como palabra de
    rima en tres. «y he de volver pa' domar» es la rima más de relleno. *Propuesta:* «o la yegua es de mirar» es
    la buena y se queda. En la del mar se puede quitar «mirar»: «Dicen que en la Costa el agua /
    no se le encuentra el final; / y yo que no tengo orilla / quisiera ver la del mar» (8/8/8/8).
    Para la última, algo más concreto que «domar», por ejemplo «y vuelvo pa' la señal» (la
    señalada de los potros).
17. **Ecos con el 06 y el 08** (voz sin dueña, contesta, nombre-sonido al final). No hace falta
    cambiar la trama: el contrapunto de coplas es lo propio del Oriente. Sí conviene anotarlo en
    el README como la nota de 07 y 08 («no leerlos seguidos») y apuntar en los recursos gastados
    «la Tapa que devuelve la voz una seca después».

## 4. Lo que funciona

- Remigio hecho entero con palabras de caballo: «blanda de boca», «había que montarlo con
  freno», «Potro apurado se boquea». Y su voz de arriero «como se dicen las cuentas del tasajo».
- La copla coja del marido y Justa contando las sílabas mientras llora y se ríe «con el mismo
  ruido». Es el corazón del relato y sale perfecto.
- «Pero si querés, vamos una vez, Justa.» / «No fueron.»
- La parte del pueblo, con su humor negro y sus consecuencias: la plata enterrada, la yegua
  tostada, el que grita su nombre siete veces y el herrero desarmado entre cuatro. También la
  copla de *no sabe relinchar* cantada a un muerto en el velorio.
- El sonido: el viento que se corta «como se siente un diente que no está», los bocados que se
  oyen a una legua, el tasajo «con un ruido de ropa tendida», el fuego que vuelve con el viento
  del levante.
- Ña Bernarda, que se contradice sola («a la cría que se nombra antes de tiempo se la lleva el
  viento» / «Una cría sin nombre se la lleva cualquiera»), y los dos pañuelos colorados.
- El final es un hecho y se entiende: la niña levantada hacia la Tapa, el llanto que nadie le
  tapa y el nombre estirado, «Calandriaaa», que cierra el «Aquí se tocaaa» del principio.

## 5. Veredicto

**Reescribir (parcial).** El relato es bueno y está cerca de 9, pero tiene que pasar por estos
arreglos:

- los dos nombres (1, 2);
- el error de las siete secas (3);
- reordenar la sección de las cuatro secas para que se pueda seguir (4);
- un arranque que no use el molde de la colección ni cuente el mecanismo antes del Bajo (5,
  obligatorio por la nota 7 de gancho).

De lo recomendable, lo que más ayuda es quitar la explicación del clímax (6) y la regla repetida
de Bernarda (7). Así el lector llega al Bajo sin saber y la copla de Remigio se entiende sola.
Retirar las dos señales de Pensantes (8) es barato. Lo demás es pulido.
