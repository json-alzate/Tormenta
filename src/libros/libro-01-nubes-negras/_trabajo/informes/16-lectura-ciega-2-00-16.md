---
estado: informe
fecha: 2026-10-23
autor: lector ciego, segunda lectura
leyó: solo mitad-1.md
---

# Segunda lectura ciega: prólogo y capítulos 1–16

## 1. ¿Quería pasar al siguiente?

| Cap. | Título | Nota | Una línea |
|---|---|---|---|
| 0 | Casiano | 9 | Gárgolas que cambian de número, el rayo, las uñas: el anzuelo funciona entero y no explica de más. |
| 1 | Otón | 9 | La votación de los once minutos y los doce «lo correcto» son la mejor escena de la mitad; el papel de Duarte cierra con un golpe limpio. |
| 2 | La lectora | 9 | El giro (la que lee es quien susurra) llega en la segunda página y lo cambia todo hacia atrás; la trenza de pelo al final es un cierre perfecto. |
| 3 | Duarte | 8 | El cascabel y la frase «déjelo, ya se le pasa» oída por fuera; la reunión en la grava aclara el juego sin volverse informe. |
| 4 | Vantre | 8 | La guerra planeada con cera y el «tramo sin viga» convencen; *Cuándo* es un final seco y muy bueno. |
| 5 | Otón | 8 | El archivo es lento, pero lo salvan las uñas rotas «menos una» y la trampa del puente, que se ve funcionar en la Mesa. |
| 6 | La lectora | 9 | La cuadra de las viejas gobernando el continente a ficha por frase; la lista de trece renglones con ella en el último es un remate fuerte. |
| 7 | Candela | 8 | El loro con la voz del padre y la botella son de lo más memorable; el regalo devuelto por la Mansa cierra con gracia. |
| 8 | Otón | 8 | La cena sin mujeres detrás de las sillas y el cencerro sin badajo; la Mansa es el personaje más nuevo y más seguro de la mitad. |
| 9 | La lectora | 9 | El registro nocturno del escritorio y la G morada; la primera mentira a la Madrina tiene la tensión justa. |
| 10 | Néstor | 7 | Cálido y bien escrito, pero es el capítulo que más se puede saltar; lo salva la respuesta falsificada «Su hijo ya lo sabe». |
| 11 | Cornejo | 8 | El ensayo con derrumbe y la muesca once en el canto de la cuña; la bajada a oscuras con Rosalba da escalofrío. |
| 12 | La lectora | 10 | El sonambulismo hacia la torre y el desdecir palabra por palabra: el mejor capítulo de la mitad. |
| 13 | Duarte | 9 | La votación demasiado fácil, las cartas falsas, y Tovar en el aljibe con *ve a beber*: inquietante y exacto. |
| 14 | Candela | 7 | El ensayo de la plaza es largo y algo repetido; lo levantan el loro en el silencio y las nubes contra el viento. |
| 15 | Otón | 9 | «Soy comadre», el corte de pelo y la torre: la Vela llegando por el oído, campana a campana, es muy buena; la nube que «no era mía» engancha. |
| 16 | Candela | 8 | La noche larga vista desde una mesa de banquete, con reses en el agua y pájaros cayendo; el «que no pare» final funciona. |

**Enganche medio: 8,4.** Los capítulos de la lectora son los que más tiran. Los de Candela, aunque tienen buenas imágenes, son los que más tienden a alargarse.

## 2. Errores y frases rotas (de más grave a menos grave)

Todas las citas están comprobadas con `grep -F` en `mitad-1.md` y aparecen una sola vez.

1. **Cap. 4 (Vantre), contradice al cap. 1.** Vantre recuerda haber contestado «lo correcto», pero en el cap. 1 su única respuesta fue «—Se votó. Siéntese.» y nunca dice esa frase. Es el error que más se nota, porque la escena de la votación es memorable.
   «había contestado: *pareció lo correcto*.» → «había contestado: *se votó, siéntese*, que era *pareció lo correcto* con menos palabras.»

2. **Cap. 3 (Duarte): un objeto que está en dos sitios.** Duarte guarda en su lata de té «el papel de Otón», el de *Yo también. Cera, no vino*. Pero ese papel lo dejó caer para Otón en el cap. 1. Otón lo tiene («—Usted me mandó el papel.») y la lectora lo encuentra en su escritorio en el cap. 9.
   «donde guardaba el papel de Otón, *yo también, cera, no vino*,» → «donde guardaba el borrador del papel de Otón, *yo también, cera, no vino*,»

3. **Cap. 15 (Otón), contradice al prólogo y al cap. 1.** En el cap. 15, Casiano le enseñó a contar las gárgolas de día y decir el número en voz alta. En el prólogo, en cambio, las cuenta de noche y se calla, y el niño «nunca, ni una sola vez, dijo cuántas había contado». En el cap. 1: «Casiano Berrío le había enseñado que las cosas que se cuentan no se dicen».
   «que las gárgolas se cuentan solo de día y se dice el número en voz alta para que conste, y que de noche no se cuentan porque sale otro número y no se sabe cuál de los dos vale.» → «que las gárgolas se cuentan pero el número no se dice, porque cada noche sale otro y no se sabe cuál de los dos vale.»

4. **Cap. 6 (La lectora), contradice al cap. 3.** Tovar dice que sus tres sordos son «la que lava en casa de Peñalver, el que ceba los perros de los Salcedo, una niña en la cocina de los Escalona». La niña «no sabe escribir. Dibujó una silla». En la cuadra, Visitación cuenta que el sordo de los Escalona es un sobrino de Pía, y que el segundo está en las carboneras de Montehueco.
   «preguntó por el sobrino de Pía, el sordo, el que nació así» → «preguntó por la niña de la cocina, la sorda, la que nació así». Hay que concordar también «Lo sentó en la cocina» → «La sentó en la cocina» y «—Es sordo, Madrina.» → «—Es sorda, Madrina.». Y además: «Allá hay otro, el de las carboneras.» → «Después se fue a ver al de los perros de los Salcedo.»

5. **Cap. 9 (La lectora): el libro está en dos sitios.** Esa noche ella le lee el barco arriba hasta que él se duerme en el sillón y no se mueve. A las tres baja al estudio y encuentra la *Relación* sujetando una hoja («Ha usado el barco de pisapapeles.»).
   «comió de pie medio pan mirando la pared y me pidió el barco.» → «comió de pie medio pan mirando la pared y me pidió el barco, y se lo dije de memoria, porque el libro no estaba en su sitio.»

6. **Cap. 11 (Cornejo): las cuentas de las vigas no cuadran.** La galería tiene ciento cuatro vigas, como dicen el cap. 4 y el propio Arenas dos líneas después. Pero 42 + 11 + 1 = 54.
   «—Cuarenta y dos vigas sanas —dijo Arenas—, once rajadas, una que llora.» → «—Noventa y dos vigas sanas —dijo Arenas—, once rajadas, una que llora.»

7. **Cap. 13 (Duarte), contradice al cap. 10.** Néstor dice: «La tinta del puerto es de humo y aceite y no huele a nada.» Duarte, en cambio, la huele a azúcar.
   «La misma tinta parda de la costa, que olía a azúcar.» → «La misma tinta de la costa, de humo y aceite, que no olía a nada.»

8. **Cap. 6 (La lectora): falta un renglón en la lista.** En la Mesa hay doce Sentados más el Cabecera, o sea trece comadres posibles; con la lectora salen catorce. Pero el texto dice «Trece renglones» y en el cap. 12 «debajo de otros doce nombres». El arreglo más pequeño es quitarle el renglón a la Costa, que de todos modos no tiene a nadie.
   «El de la Costa sin nadie: una cruz.» → «El de la Costa no tiene renglón: una cruz en el margen.»

9. **Caps. 12 y 15: el tiempo no corre para la lectora.** En la crecida primera ella lleva «once años» en la casa, y en la crecida segunda sigue llevando once. Todas las demás cifras avanzan al pasar el año: Néstor pasa de 3 a «Cuatro años sin ver esa letra», tiene 20 y luego 21 años, Arenas pasa de 34 a 35, el loro de 35 a 36 y Efrén de 16 a 17. Habría que cambiarlo en todas las apariciones de la crecida segunda: «y que yo llevo once años oyendo sin escucharlo», «—Once años.», «callo de once años de libros», «en once años no lo había pronunciado». Por ejemplo:
   «Llevaba once años oyéndola en voz baja y cinco» → «Llevaba doce años oyéndola en voz baja y seis»

10. **Cap. 14 (Candela), contradice al cap. 7.** De la mujer de la pollera verde, el cap. 7 dice «Nadie sabía desde cuándo.» El cap. 14 la nombra («la Nicolasa») y le pone una fecha exacta.
   «que llevaba once años bailando sin parar desde el entierro de su marido» → «que bailaba sin parar desde antes de que nadie se acordara»

11. **Cap. 14 (Candela), contradice al cap. 7.** En el cap. 7, durante las nueve noches, Candela «abría el cajón del escritorio y la miraba» entre pieza y pieza, así que no cabe en «quizá diez veces» en treinta y seis años.
   «había abierto ese cajón quizá diez veces» → «había sacado esa botella del cajón quizá diez veces»

12. **Cap. 1 (Otón): la hora no da los minutos.** El voto empieza cuando el reloj «acababa de dar las cuatro» y termina cuando «dio el cuarto». Eso son quince minutos, y Otón cuenta «Once minutos».
   «El reloj de la torre dio el cuarto cuando el hermano mayor decía» → «El reloj de la torre no había dado todavía el cuarto cuando el hermano mayor decía»

13. **Cap. 8 (Otón): la Mansa queda contada entre los hombres.** «Los cuatro hombres más poderosos» la incluye. Y cuando ella dice «Yo pongo las vacas», en la mesa hay cinco hombres, no cuatro.
   «los cuatro hombres más poderosos del continente hablaban como gente que acaba de aprender» → «los cuatro Sentados más poderosos del continente hablaban como gente que acaba de aprender». Además: «porque los cuatro hombres tardaron un momento» → «porque los hombres tardaron un momento».

14. **Cap. 11 (Cornejo): la olla reaparece.** Rosalba «la dejó en el suelo, con cuidado, al lado del primer muerto de la fila», y en la jaula vuelve a tenerla en el regazo.
   «Cornejo oyó a la cocinera acomodarse la olla en el regazo.» → «Cornejo oyó a la cocinera acomodarse las manos en el regazo.»

15. **Cap. 6 (La lectora): frase rota.** La relativa no tiene preposición y la frase no se sostiene.
   «Trece renglones, con su letra pequeña y apretada, la que le hace falta la uña larga del meñique para no emborronar.» → «Trece renglones, con su letra pequeña y apretada, la que necesita la uña larga del meñique para no emborronarse.»

## 3. Dónde me perdí

1. **¿De quién es la torre del reloj? (caps. 1, 12 y 15).** En el cap. 1 el reloj de la torre se oye desde el salón del palacio, y Casiano muere en la torre del palacio. En el cap. 12 la Madrina dice «Esta casa tiene la torre del reloj, hija, la que se ve por encima del palacio», y la lectora sube a ella desde el cuarto de Otón. En el cap. 15, desde esa misma torre, Otón ve «al palacio de la Mesa, que tenía debajo», pero también encuentra en el parapeto rayas de uñas que «podían ser suyas» y recuerda haber contado los escalones a los seis años, con Casiano. No supe si son dos torres o una, ni si el sitio donde murió Casiano es el mismo donde Otón estuvo a punto de caer. Si el autor quiere el eco, hay que decirlo; si no, hay que separarlas.
2. **«Escalona, con la boca cerrada, dijo que eso no hacía agua.» (cap. 1).** No entendí si Pía Escalona contesta «lo correcto» como los demás o se sale del coro. Como la escena depende de que las doce respuestas sean iguales, esta es justo la que no se puede dejar ambigua.
3. **«Dijo que en Herrumbre se podía poner a golpear el hierro» (cap. 8).** Herrumbre aparece aquí por primera vez, sin presentación, cuando hasta entonces todo era Yunque y «el Norte». Tardé en deducir que Herrumbre es la Silla y Yunque su ciudad. Bastaría una aposición la primera vez.
4. **«*Los Vados ponen la Vela.*» (cap. 8).** «La Vela», con mayúscula, es aquí el nombre de la noche. Pero el libro también usa «vela» para medir la noche («A la cuarta vela de la madrugada», «a la tercera vela», «Era la segunda vela»). En los caps. 15 y 16 los dos sentidos se cruzan en cada página («la Vela» contra «la tercera vela»), y tuve que releer varias veces para saber si hablaba del acontecimiento o de la hora.
5. **«—Ese no es nudo de la Cuerda —dijo Lázaro, y la guardó—. Los de la Cuerda son de mes.» (cap. 5).** Es la única referencia del archivo que no consigo enganchar con nada de la mitad. El libro *Chaturanga* y los cuadritos del margen se entienden como misterio sembrado. «La Cuerda», en cambio, suena a algo que el lector ya debería saber, y no lo sabe. O le falta media frase o sobra.

## 4. ¿Está lista esta mitad para que el autor la lea como versión final?

**No, todavía no, aunque le falta poco.** La prosa, la estructura y el enganche ya son de versión final (8,4 de media, sin ningún capítulo flojo). Pero quedan cuatro contradicciones que cualquier lector atento ve sin ayuda: el «lo correcto» de Vantre, el papel de Duarte que está en dos sitios, lo que Casiano le enseñó y la niña sorda que se vuelve sobrino. Hay que arreglarlas antes de dársela. Los quince arreglos son de una frase cada uno, y sumando la aclaración de la torre se hacen en una pasada.
