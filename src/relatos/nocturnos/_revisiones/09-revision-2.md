# Revisión 2 — «Con una seca de atraso» (reescritura del 2026-10-24, 4.674 palabras con front-matter)

Revisor independiente: no escribí el borrador, ni la revisión 1, ni la reescritura. Leí primero el
relato solo y después lo comparé con `09-revision-1.md` y `09-aplicado-1.md`.

## Comprobaciones

- **Palabras prohibidas (`grep -wi`):** ninguna. Busqué ajedrez, jaque, tablero, peón, hechicero,
  hechizo, conjuro, magia, portal, dimensión, plano astral, pensante, Dios, santo, iglesia y misa, y
  también mate, tablas, demonio, alfil, torre y dama. Los diálogos van con raya. No salen «Como tú
  digas» ni «Como ustedes digan». «Como si»: 0. Tampoco hay «de repente», «susurró», «no pudo
  evitar», «una mezcla de» ni «algo en su interior». El único «sino» es «no obedecían sino a los
  gritos», que no es el molde «no era X, sino Y».
- **Nombres (`grep -rn` en `src/`, sin contar `_revisiones/` ni `estado.md`):** Justa, Saravia,
  Filemón, Lucero, el Atanasio, Cupertino, Godoy, Urbano, Oropesa, la Calandria, el Rosillo, la
  Tapera y el Bajo no salen en ningún otro archivo. Tampoco salen variantes cercanas (Filom-, Lucer-,
  Atanas-, Cupert-, Urban-, Orop-, Rosill-, Calandr-, Justin-). El cambio de Remigio y de Pancracio
  quedó limpio. Hay tres roces:
  - **Pozo Ancho / Pozoseco (libro 1, cap. 22).** Es el único roce serio, y no es tanto por el
    nombre como por la frase. El cap. 22 dice: «Pozoseco eran once casas de adobe y un granero de
    piedra al borde de una laguna negra». El relato dice: «Eran once ranchos de adobe y cuero
    alrededor de un jagüel de agua gruesa». Se repiten el «Pozo-», el número, el adobe y el agua, y
    además en los dos sitios el pueblo arde. Quien haya leído el libro lo reconoce. Lo arregla una
    frase (arreglo 1). Si se quiere quitar también el «Pozo-», **La Querencia** está libre (0 en
    `src/`) y es palabra de caballo, pero eso supone cambiar el nombre en 15 sitios y no lo pido.
  - **Ña Bernarda, partera.** El libro 1 tiene a **Ña Petrona**, partera de El Totumo (caps. 24 y
    30, `reparto-menor.md`), y el «Ña» también sale en los nocturnos 01 y 05. Los nombres no se
    parecen y ella es figura de paso, así que puede quedarse.
  - **Bernarda / Bernardino** (epub, relato 02, l. 265): figura de paso en otro libro. Puede
    quedarse, como ya dijo la revisión 1.
- **Oriente (`las-ocho-sillas.md` §5):** está todo y sin calcar la ficha. Hay viento continuo,
  pasto hasta el estribo, la quema que «se veía desde las lomas de Sal», ni un árbol, bosta,
  tasajo, la Tapa baja («Aquí se tocaaa, compa»), coplas, palabras de caballo (buena de boca,
  montarlo con freno, potro apurado se boquea), vocales estiradas, el enganchador y los jinetes que
  se van con el que pague. La comadre Ursulina asoma sin nombre en las «cantoras de oficio». El
  voseo es constante y no se cae en ningún diálogo.
- **Recursos y fondos gastados (README):** no hay sorderas, viudas (Filemón se va, no se muere),
  consejo susurrado a un dormido, narradora vieja, niña de trece crecidas, recaudador ni pariente
  reconocido por la mano. Ahora el arranque es un diálogo, cosa que no hace ningún otro nocturno, y
  no usa ninguno de los arranques gastados. Quedan parentescos de fondo que no se arreglan con una
  frase y que hay que apuntar en el README:
  - con el **05** y el **10**: lo que se dice se queda guardado en algo (el queso, la barra, aquí
    la Tapa) y ese algo lo suelta después. El 09 es el tercero con esa premisa;
  - con el **06**: la voz que suena sin su dueño, ahora sin la primera frase;
  - con el **08**: la contesta, y una mujer que al final suelta delante del pueblo un sonido que es
    un nombre;
  - con el **02**: el mar como deseo de tierra adentro y el hombre que se va con una recua o un
    arreo.

  Mi recomendación para el README: «no leer seguidos 05/09/10 ni 06/08/09». En recursos gastados,
  apuntar «la Tapa que devuelve la voz una seca después», «el contrapunto de coplas» y «la madrina
  que da nombre a la cría». En lugares, añadir Pozo Ancho, el Bajo y la Tapera.
- **Ecos de frase con la colección:** «con veintitrés crecidas y un tizón en la mano» (l. 11) usa
  la misma cifra y la misma construcción que el segundo párrafo del 08 («con veintitrés crecidas
  todavía le pasaba lo de la espalda»). Lo arregla el arreglo 2. El de «La voz se fue… arriba» con
  el cierre del 08 ya está quitado.
- **Cronología de las secas.** Ahora se puede seguir:

  | Seca | Lo que pasa | Lo que suelta la Tapa |
  |---|---|---|
  | 1 | Justa canta *Siete secas con padrillo* | nada |
  | 2 | Filemón canta solo el último día | la copla de ella, delante de los mozos |
  | 3 | Justa canta *Que relinche*, con él al lado | *No sabe relinchar* |
  | 4 | Urbano va a ver | *Que relinche* |
  | 5 | van once y hablan | lo de la 4 |
  | 6 | va medio Pozo Ancho a escuchar; el herrero; el pacto | lo de los once |
  | 7 | Justa pregunta por el mar | (poco: el pueblo fue a escuchar) |
  | 8 | ronquidos (ella) y *Dicen que mi mujer canta* (él, solo) | la respuesta del mar y «vamos una vez» |
  | 9 (fuego) | Justa canta *La yegua que no preñaba*; al final de la seca Filemón va a escondidas | lo de la 8 |
  | 10 | Justa, con la niña | lo de ella y lo de él de la 9; el nombre |

  «Así se hablaron seis secas» corresponde a la 3–8, y «la última de las seis» es la 8. Hay un solo
  punto flojo, que no pide arreglo. La respuesta del mar suena en la 8, así que Filemón la cantó en
  la 7, después de oír la pregunta en vivo. Pero la copla del título («yo la oigo con una seca / de
  atraso») da a entender que él la oye por la Tapa. Se sostiene porque en la 3 él ya la oyó en vivo
  («con Filemón al lado»), y la copla se lee como preferencia, no como regla. El lector no se
  pierde.
- **Edades:** Justa tiene 23 crecidas en la petición y 7 secas de casada en la seca 1, o sea unas
  30. En la 10 tiene unas 39, y es su primera cría después de dieciséis secas: verosímil. Filemón le
  lleva 12, así que se va al arreo con unas 51. Urbano tiene 80. Las «trescientas crecidas» de
  Bernarda son un guiño a la Concordia y no la contradicen.
- **Embarazo:** lo sabe «desde antes de la quema» por el olor de la bosta. Al final de la seca
  tiene «la barriga grande», y la niña nace «en lo más hondo del agua». Cuadra si la seca es más
  corta que el agua (el 02 dice que en Sal «la seca es corta»). En la seca 10 la niña tiene «de
  meses»: cuadra. Que Filemón la cante por «la manera de andar» y no por haberla oído es justo lo que
  hace el clímax, porque la copla de ella todavía no había bajado.
- **La pierna rota:** es la derecha, la entablillan con costillas de vaca porque no hay palo, «a
  fines de la seca, con la pierna desinflamada a medias», vuelve «hinchada como una bota» y en la
  cuenta aparecen las «costillas de vaca en la pierna». La cuenta del clímax cuadra: la Tapera está a
  dos días hacia el poniente (cuatro ida y vuelta) y él tardó ocho, que son los tres de ida al Bajo,
  los tres de vuelta y dos allí. La plata «pagada por adelantado» frente al «resto de la plata» es
  ahora una pista y no un descuido.
- **Métrica de las coplas.** Las ocho que se citan son octosílabos con rima asonante en los pares
  (2.º y 4.º), contando las sinalefas y la aguda final. La de Filemón cojea donde el texto dice que
  cojea: 9 sílabas en el primer verso y 7 en el último. En «en la mar no hay dónde echarse» hacen
  falta dos sinalefas («no hay», «dónde echarse») para que salgan 8. Es legítimo y sirve para el
  «Esa ya estaba bien medida». Cinco de las ocho riman en *á* aguda (preñar/mirar, mirar/relinchar,
  esperar/acá, final/mar, andar/destetar). Es mucho, pero es el género, y las tres que no lo hacen
  (conocer/comer, cantor/mejor, barriga/cría) caen en buen sitio.
- **Final:** es un hecho y se entiende. Justa saca a la niña al aire del Bajo, la deja llorar y
  dice el nombre que él le pidió, estirado como se habla en la marca: «Calandriaaa», que contesta al
  «tocaaa» del principio. No hay lección ni humo.
- **Tics y repeticiones.** «igual que» sale 3 veces, «un rato largo» 2 y «colorado/a» 4. Hay
  bastantes frases que se repiten a propósito: «levantaron la cabeza y la bajaron otra vez», «uno
  aquí, otro allá», «voz de fogón», «sin tonada», «la de todos los días», «orejas para arriba» (4) y
  «se sacó / se anudó el pañuelo». En un relato sobre una Tapa que devuelve lo dicho, que la prosa
  devuelva frases es coherente, y lo acepto. Hay una repetición que no es buscada: «la misma voz con
  que pedía la sal» (l. 35) y «si ella le pedía la sal» (l. 74). Quedan dos deslices de gramática:
  «no les corregía» y «de qué hacer una tablilla».

## 1. Notas

| Criterio | Nota |
|---|---|
| Gancho | 9 |
| Voz / personajes | 9 |
| Naturalidad | 8 |
| Sensorial | 9 |
| Estructura y ritmo | 8 |
| Final | 9 |
| Sintonía con Terrahonda | 9 |
| **Global** | **9** |

El arranque nuevo es el mejor de la colección. Es un diálogo de cinco palabras de caballo que retrata
a los dos y al pueblo. Además «no le encontró nada que corregir» deja preparada la costumbre de contar
sílabas que paga en el clímax. Todas las secciones terminan empujando: «Aquí se tocaaa», «si a una
legua y sin viento se oye una copla», «Ella la oyó sola». La sección de las seis secas ya se sigue, y
la del pueblo (la plata enterrada, la yegua tostada, el herrero desarmado entre cuatro, *No sabe
relinchar* cantada a un muerto) tiene el humor negro y las consecuencias materiales que pide la
mezcla. Naturalidad y estructura se quedan en 8. La sección del fuego mete ocho sucesos en
poco espacio y tiene el único párrafo que explica (ver peor pasaje). También quedan una repetición
involuntaria y dos deslices. El global sube a 9 porque el corazón del relato no tiene fallos: la copla
coja, la cuenta de los ocho días y el nombre.

## 2. Peor pasaje

> Tantas secas sin cría y ahora esto, en el año del fuego: no se atrevía a nombrarlo ni dentro de la cabeza, por si Ña Bernarda tenía razón también en eso y lo que se nombra antes de tiempo se lo lleva el viento.

Es lo único en todo el relato en que el narrador explica a Justa en vez de mostrarla. Además repite
casi palabra por palabra el refrán de Bernarda de la l. 35 («a la cría que se nombra antes de tiempo
se la lleva el viento»), que ya trabaja solo y vuelve en la escena del parto («Una cría sin nombre se
la lleva cualquiera»). Con la tercera vez, el «Todavía no» y el «Calandriaaa» del final llegan ya
explicados. Si se corta en «ni dentro de la cabeza», gana el contraste: no se atreve a decirlo ni por
dentro y va y se lo canta a la Tapa.

## 3. ¿Se notan los parches?

Casi no. El arranque nuevo, la cuenta desnuda del clímax, la Calandria como madrina de la remuda
desde el principio y el «Lo vio sacarse el sombrero… No oyó nada» están bien cosidos. El recuerdo del
techo y el grito que se lleva el viento prepara la seca 2 sin que se note. Quedan tres costuras
pequeñas:

- l. 25, «con palabras de caballo… con menos palabras que ninguno»: la doble «palabras» es lo que
  queda de quitar un «igual que» (arreglo 3).
- l. 188, «igual que la había mirado la tarde de la primera copla»: explica la rima con la l. 54 en
  lugar de dejar que suene. Si se repite la frase tal cual, el eco funciona solo y el «igual que»
  baja a 2 (arreglo 7).
- l. 148, «Esa seca, la última de las seis»: se nota que es contabilidad, pero es la que hace
  seguible la cronología, así que se queda.

## 4. Arreglos finales

1. **(Obligatorio)** «Eran once ranchos de adobe y cuero alrededor de un jagüel de agua gruesa» →
   «Eran catorce ranchos de cuero y adobe arrimados a un jagüel de agua gruesa». Así no calca la
   frase de Pozoseco en el cap. 22 del libro 1 («Pozoseco eran once casas de adobe… al borde de una
   laguna negra»).
2. «con veintitrés crecidas y un tizón en la mano» → «con veintiuna crecidas y un tizón en la mano».
   Quita el eco con el 08 («con veintitrés crecidas todavía…»). «Veintiuna crecidas» no sale en
   `src/`, y las edades siguen cuadrando: unas 28 en la seca 1 y unas 37 con la cría.
3. «como los demás hombres de la marca pero con menos palabras que ninguno» → «como los demás
   hombres de la marca, aunque decía menos que ninguno».
4. «Cupertino, que era el más joven, se ponía colorado si ella le pedía la sal.» → «Cupertino, que
   era el más joven, se ponía colorado si ella le pasaba el tasajo.». Quita la repetición con la voz
   de Bernarda «con que pedía la sal».
5. «Tantas secas sin cría y ahora esto, en el año del fuego: no se atrevía a nombrarlo ni dentro de
   la cabeza, por si Ña Bernarda tenía razón también en eso y lo que se nombra antes de tiempo se lo
   lleva el viento.» → «Tantas secas sin cría y ahora esto, en el año del fuego: no se atrevía a
   nombrarlo ni dentro de la cabeza.» (peor pasaje).
6. **(Obligatorio)** «y la madre no les corregía.» → «y la madre no se lo corregía.» (es un error de
   gramática y cierra una sección).
7. «Él la miró un rato largo, igual que la había mirado la tarde de la primera copla, desde arriba
   del caballo.» → «Él la miró desde arriba del caballo un rato largo.». Repite tal cual la frase
   de la l. 54 en lugar de explicarla.
8. «porque en la marca no había una vara de palo derecho de qué hacer una tablilla» → «porque en la
   marca no había una vara de palo derecho con que hacer una tablilla». Es un relativo con
   antecedente, así que no lleva tilde.

Cada texto actual da exactamente 1 resultado con `grep -F` en el relato. El único nombre que propongo
(La Querencia, opcional) está libre en `src/`.

## 5. Veredicto

**Pasa.** Global 9: gancho, voz y final están en 9 y ninguna nota baja de 8. La reescritura resolvió
todo lo obligatorio de la revisión 1. Están los dos nombres, desaparece el error de las siete secas,
la cronología de las seis secas se puede reconstruir y el arranque no usa el molde ni adelanta el
mecanismo. Lo recomendable más valioso también está: la cuenta del clímax queda desnuda y Bernarda
ya no explica la regla. Para pasar hacen falta el arreglo 1 (el calco de una frase del libro 1) y el
6 (gramática al cierre de una sección). El 5 es el que más mejora la página. Los demás son pulido de
una frase y no tocan la trama. Queda fuera del texto, para quien actualice el README, anotar los
parentescos de fondo con el 05, el 10, el 06 y el 08.
