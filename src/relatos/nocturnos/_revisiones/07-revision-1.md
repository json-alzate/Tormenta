# Revisión 1 — «La cítola» (borrador del 2026-10-24, 4.976 palabras con `wc -w`)

Comprobaciones:

- **Palabras prohibidas:** 0. Grep de ajedrez, jaque, tablero, peón, hechicero/a, hechizo, conjuro,
  magia/mágico, portal, dimensión, plano astral, pensante, Dios, santo/a, iglesia, misa, demonio,
  mate, tablas, torre, alfil, dama y chaturanga. No sale nada, y tampoco el falso positivo de
  «camisa». No aparecen «Como tú digas» ni «Como ustedes digan».
- **Nombres propios** (`grep -rn` en `src/`, sin contar `_revisiones/` ni `estado.md`): Eutimio,
  Lezcano, Melitón, Gabina, Valerio, Ildefonso Aldaz, Tobalo, Fulgencia, Barbadillo, el Tajuelo y
  El Rastrojo solo salen en este relato. Probé también variantes cercanas (Sabina, Fulgencio, Alday,
  Eutiquio, Valeria): limpias. El único nombre que se acerca a otro es Tobalo, por el Tobías Marimón
  del 06, y no hace falta cambiarlo. Del mundo y que valen: la Tapa, la Silla, Cañada, «la capital»
  (que no se nombra) y la crecida/la seca/el agua, todos bien usados. En el libro 1 no hay
  personajes ni lugares de aquí. «Camino real» también sale en el 03, pero es un nombre común.
- **Sintonía con Cañada** (`las-ocho-sillas.md` §4): está casi todo lo de la ficha. Molinos de
  madera que crujen toda la noche, tamo que pica en el cuello, álamos, cuentas en fanegas y en
  bueyes, refranes de siega (lo de «cada espiga tiene su hoz» sale ampliado en el canto del
  manijero), tuteo «hasta a los perros» y el usted del comisionado tomado «por soberbia». La guerra
  y la requisa de grano encajan en las crecidas 3–5 sin nombrar a nadie. Que las mujeres jueguen a
  la cuadra los miércoles es un guiño mínimo al juego nacional y a las comadres (`motivos.md`), y es
  aceptable. No hay mudas ni trama del libro 1.
- **Cuentas de maquila:** cuadran. 1 celemín = 4 cuartillos y 1 fanega = 12 celemines. La maquila
  vieja es de 1 celemín por fanega, así que por media fanega toca ½ celemín, que son 2 cuartillos, y
  eso es justo lo que Eutimio mide en el montoncito (§75). La maquila de la Silla, ½ celemín por
  fanega, es en efecto «la mitad de la de siempre». Lo de «doce fanegas y un celemín» de Aldaz se
  sostiene: es el resto del trigo sucio que queda en la piedra y en el harinal (y de ahí la tierra
  que cruje). Además deja la ironía de que la harina de las espigadoras termina en el pan de la
  tropa.
- **La lógica de moler sin que la cítola se calle** (§79) se explica una vez, con claridad, y la
  escena de §173–185 la cumple al pie de la letra. El fallo del costal vuelve inevitable que la
  cítola se calle. Funciona.
- **Edades y tiempos:** no cuadran (ver obligatorio 2). Tampoco cuadran los «doce días» de insomnio
  de Aldaz ni cuándo empieza la molienda (recomendables 6 y 8).
- **Recursos gastados:** el arranque «N crecidas/moliendas… en todo ese tiempo… lo único que…»
  (obligatorio 1) y la cuenta regresiva del 06 (obligatorio 4). Además hay calcos de frase y de
  mecanismo con el 06 (obligatorio 3). No hay sorderas (al contrario: es un oído prodigioso), ni
  viudas, ni entierros, ni consejo susurrado, ni niñas de trece crecidas.
- **Tics:** «como si» ×0. «No era X, sino Y» ×0, aunque hay una variante: «La aldaba no sonó.
  Alguien la estaba levantando…», que funciona. Hay tres anáforas de tres («Pensó en…» ×3, «Oyó…»
  ×3, «Con…» ×3). «La cítola golpeaba.» sale como frase suelta ×5 y «toc» en serie ×6. Hay tres
  «que es…» explicativos del narrador. Casi no se nombran emociones. No hay «susurró», «de repente»
  ni «sintió que».

## 1. Notas

| Criterio | Nota |
|---|---|
| Gancho | 7 |
| Voz / personajes | 8 |
| Naturalidad | 8 |
| Sensorial | 9 |
| Estructura y ritmo | 8 |
| Final | 8 |
| Sintonía con Terrahonda | 9 |
| **Global** | **8** |

El gancho baja a 7 solo por la primera frase. La primera página, desde la segunda frase, es de lo
mejor de la serie: el mecanismo de la cítola, el refrán, oír el trigo en el golpe, la arena. El
global se queda en 8 porque el corazón del relato, aunque es suyo, se apoya en tres recursos ya
vistos: el molde de arranque, la vela y la identificación por la nariz del 06, y la cuenta atrás.

## 2. Peor pasaje

> Pensó en Valerio, que se volvió dos veces en la curva y la tercera ya no. Pensó en lo que comería
> la tropa, si comía, y en la harina que Tobalo se llevaba cada tercer día en las mulas hasta el
> camino real, de la que algún costal tendría que llegar a un muchacho con las manos de su abuelo.
> Pensó en los muertos de hambre que bajaban a hacerse el pan que no comieron.

Es una anáfora de tres que funciona en automático, y las tres cosas que piensa ya las sabe el
lector: la curva de §31, la harina de Tobalo de §51 y la leyenda que la Fulgencia acaba de contar
casi con las mismas palabras («que vienen a la piedra a hacerse el pan que no comieron»). Es el
único párrafo del relato en el que el narrador repasa en vez de avanzar. Encima subraya «las manos
de su abuelo», que debería quedarse callado para que la mano «fría, de dedos largos» de §197 suene
sola.

## 3. Problemas, por prioridad

### Obligatorios

1. **La primera frase repite el arranque gastado** (README: «N crecidas…» en 01, 03 y 05).
   > Eutimio Lezcano durmió treinta y una moliendas al lado de un listón de fresno que golpeaba
   > contra una piedra, y en todo ese tiempo lo único que lo despertó fue que el listón se callara.

   El calco es completo. Tiene el esquema nombre + verbo + N unidades de tiempo + excepción del 01,
   el 03 y el 06. El 03 dice incluso «durante treinta y una crecidas». Repite el «y en todo ese
   tiempo» del 05 y el «Lo único que…» del 04. Además, la frase contradice el mecanismo: dice que el
   listón «golpeaba contra una piedra», y §11 dice que cae «contra la canaleja».
   *Propuesta:* abrir con un hecho contado por otro, sin cifra de tiempo y sin excepción:
   > Un tratante de las lomas le echó arena a un costal de trigo para que pesara, y el molinero de
   > El Rastrojo, que estaba dormido, lo oyó.

   La frase siguiente puede ser «Lo oyó en la cítola.», y de ahí se pasa a §11 tal como está. En
   §15, la anécdota de la arena se reduce a su remate (el rechinar, la mano en la tolva, el tratante
   echado a las tres de la mañana, «oía dormido las trampas ajenas»), porque ya viene anunciada.
   Otra opción, también con molde nuevo, es empezar con el refrán en boca de Melitón: «—Piedra sin
   trigo, fuego en la casa.», y quitarlo de §13.

2. **Las cuentas de edad no cuadran.** Según §13–15, Eutimio duerme junto a la cítola desde niño.
   Lleva «Treinta crecidas de casados, la mitad de cada una en camas distintas.» y tiene un hijo de
   veinticuatro. Pero el relato insiste en «treinta y una moliendas» (§9, «Escuchaba la cítola desde
   hacía treinta y una moliendas» en §173, «era el silencio que lo había despertado treinta y una
   moliendas» en §189). Con esas cifras habría empezado a dormir en el molino un año antes de
   casarse. Además, «A las treinta crecidas oyó en sueños que la cítola rechinaba» puede leerse como
   edad o como años de molienda, y va justo antes de otro «treinta». *Propuesta:* quitar la cifra de
   moliendas en todas partes. En §173: «Escuchaba la cítola desde niño». En §189: «el silencio que
   lo había despertado toda la vida». En §15: «La molienda en que cumplió treinta crecidas oyó en
   sueños…», o mejor quitar la edad. Se mantienen las treinta crecidas de casados y los
   veinticuatro de Valerio.

3. **Calcos de frase y de mecanismo con el 06** («Fiado»):
   - La vela. En el 07: «La noche siguiente no se acostó. Se sentó en el taburete contra la pared,
     con el candil prendido y la escoba en las rodillas, decidido a ver.» En el 06: «A la noche
     siguiente no se acostó. Se sentó adentro, al lado de la puerta, con la espalda contra la
     pared». Es casi la misma frase.
   - La identificación de la persona querida por un sonido de la nariz a un palmo de la cabeza. En
     el 07: «Él sentía el calor de un cuerpo de pie a un palmo de su cara» y «Luego oyó la
     respiración irse hacia la puerta. Por la nariz, con un silbidito al final, de tetera lejana.».
     En el 06: «a un palmo de su oreja, el carraspeo. Era un *hm* corto, por la nariz, el que Aminta
     hacía todas las madrugadas». Coincide con el resto del esqueleto: la mujer de la casa es quien
     sale de noche y a la mañana siguiente queda una marca en su cuerpo. El esqueleto se puede
     quedar, porque la maquila honrada y el molino son de este relato, pero no esas dos frases.

   *Propuesta:*
   - Para la vela, usar algo del oficio que además explique por qué amanece en el suelo: «La noche
     siguiente no se acostó. Se sentó en la banqueta de una pata, la de ordeñar, que tira al suelo
     al que se duerme, con el candil prendido y la escoba en las rodillas.»
   - Para Gabina, quitar §211 entero. La señal queda en el pulgar por las cejas, que es solo de este
     relato, y en la harina entre los dedos de los pies. Esto resuelve también que el prodigio se
     explique tres veces: la ceja, más la explicación de §209, más el silbidito, más los pies. Para
     que la ceja no necesite explicación, plantarla en §17: «Gabina, su mujer, durmió con él en el
     molino la primera crecida de casados, no pegó el ojo una sola noche y se las pasó quitándole la
     harina de las cejas con el pulgar.» Después, cortar §209 («Era una cosa que Gabina hacía… No lo
     había vuelto a hacer en treinta crecidas.»). Cambiar también «a un palmo de su cara» por otra
     medida, como «a la altura de su cara».

4. **La cuenta regresiva es un recurso ya gastado (06), y aquí sale dos veces en la misma
   escena.** «Quedaba poco. Quedaba un palmo. Quedaban cuatro dedos.» y «Faltan diez golpes. Faltan
   seis. *Ahora*.» en §173, y otra vez «Cuatro dedos. Dos.» en §185. A eso se suman los recuentos de
   golpes para dormirse («Llegó a ciento ochenta», «se durmió al golpe noventa», «no llegó a
   veinte»). *Propuesta:* en §173, que la cítola suba de tono sin cifras («Quedaba poco») y que la
   espera compartida se cuente sin números: «y Eutimio, sin querer, se puso a esperar con ellos, y
   supo el golpe antes de que llegara. *Ahora*.» En §185, cortar «Cuatro dedos. Dos.». De los
   recuentos para dormirse, dejar solo el último («no llegó a veinte»), que cierra la sección.

### Recomendables

5. **El peor pasaje** (§115, citado arriba). *Propuesta:* dejar un solo pensamiento, el de la
   harina que llega a la tropa, sin «las manos de su abuelo», y saltar a la hoz: «Pensó en la
   harina que Tobalo se llevaba cada tercer día hasta el camino real. Esa noche puso la hoz de su
   padre debajo del jergón…».

6. **El insomnio de Aldaz.** Aldaz dice «No duermo desde que salí de la capital.», y desde entonces
   han pasado la medición en las eras, el bando, la quema y doce noches de molienda. Sin embargo,
   Eutimio «pensó que hacía doce días que ese hombre no dormía». *Propuesta:* «pensó que ese hombre
   no dormía desde que salió de la capital».

7. **La picadura de la piedra.** «Abrió el libro encima de la piedra parada, porque era la hora de
   picarla» le da la razón a Eutimio («Hay que picarla») justo antes de que Aldaz lo desmienta con
   «La piedra la picó usted la semana pasada, que yo lo vi.». Hay otro detalle: con la tolva a
   medias, la correa va floja, así que la cítola no «colgaba quieta de su correa». *Propuesta:*
   «encima de la piedra, que Eutimio había parado para barrer el harinal», y «la cítola, que con la
   piedra parada se había quedado tiesa sobre la canaleja».

8. **¿Cuándo empieza la molienda?** En §17 dice «de la trilla al final del agua, que es lo que dura
   la molienda», y en §51 «La molienda empezó con la primera agua, cuando el caz se llenó.», con §19
   añadiendo que en la seca el caz va sin agua. *Propuesta:* en §17, «de la primera agua al final
   del agua».

9. **El estribillo de la cítola, de más.** «La cítola golpeaba.» sale suelta ×5 (§71, §85, §155,
   §169, §213) y «toc» en serie ×6. Como motivo, se cansa. *Propuesta:* dejar tres: §71, §169 y el
   «Toc.» solo de §199, que es el mejor. En los demás sitios basta con el número de golpes o con
   nada.

10. **Sentencias y avisos del narrador.**
    - «y todo lo que supo lo supo por el oído, que es por donde había sabido siempre todo lo que le
      importaba.» es un cierre-sentencia, y lo que dice ya lo demuestra el relato entero. Cortar
      desde «que es por donde».
    - «Y Eutimio hizo lo que había hecho toda la vida.» anuncia el gesto que viene después. Cortar:
      con «—Nada. La tolva» basta.
    - «Eso lo asustó más que las huellas.» puede quedarse, porque es corta y el argumento que sigue
      la justifica.

11. **Una pista que se desperdicia.** «La tolva estaba por la mitad, que era como él la había
    dejado.» El lector no sabe todavía que en una noche de molienda la tolva se vacía y que Eutimio
    se levanta a llenarla (eso se sabe en §195). Tal como está, se lee como tranquilidad, cuando es
    la primera prueba de que alguien la ha llenado. *Propuesta:* «La tolva estaba por la mitad, como
    él la había dejado al acostarse, y él no se había levantado a llenarla.»

12. **La mano fría necesita una semilla.** La mano «fría, de dedos largos» junto a la tolva es el
    escalofrío del relato: Valerio, muerto, es quien echa el trigo en el golpe justo. Pero el texto
    afirma «Eso no lo sabía hacer nadie más que él.» y nunca deja ver que Valerio aprendió a oír la
    tolva. *Propuesta:* en §31, media línea sin subrayar, por ejemplo «que de niño se dormía en el
    jergón de su padre contando los golpes». Y no repetir «las manos de su abuelo» en §115 (ver 5).

13. **La sección 2 es lenta** (§29–61, unas 1.000 palabras de requisa antes del primer montoncito).
    Está bien escrita y tiene consecuencias materiales, pero el prodigio no llega hasta el 35 % del
    relato. *Propuesta:* quitar la frase «Fue una cosecha mediana, la clase de cosecha que en otra
    crecida se habría olvidado.» y empezar con «Esta no se olvidó…». Quitar también el chiste de las
    espigadoras («—¡Que espiguen en la capital!»), que se ríe «sin ganas» y repite la réplica de
    Barbadillo.

14. **Juego de palabras con El Rastrojo.** Que el pueblo se llame El Rastrojo y los rastrojos sean
    el centro de la trama confunde a veces («trigo de rastrojo», «los rastrojos de todo el término»)
    y llega al guiño en «Olía a lana y a humo de rastrojo, que era a lo que olía todo El Rastrojo
    esa crecida.». *Propuesta:* cambiar el nombre del pueblo; Valdecañas y Las Parvas no salen en
    `src/` (comprobarlo otra vez con grep antes de usarlo). Si el nombre se queda, al menos quitar
    esa frase.

15. **Gabina dice el tema en voz alta.** «Tú solo oyes cuando algo se calla.» enuncia la tesis del
    relato. Se salva por la réplica («—Pues cállate tú, a ver.»), que es muy buena. Se puede dejar.
    Si se quiere afinar, más concreta: «Tú lo que oyes es cuando algo se para.»

## 4. Lo que funciona

- El mecanismo de la cítola y su lengüeta, contado con oficio y en una sola pasada, y el refrán
  «Piedra sin trigo, fuego en la casa». Las reglas quedan puestas para que el clímax sea inevitable.
- Oír el trigo en el golpe: el candeal «de nudillo en puerta», la cebada flaca, «ese se mojó» dicho
  dormido. Es el don del personaje y está demostrado, no afirmado.
- Aldaz es de los mejores secundarios de la serie: la tos para adentro, la letra de hormiga, el
  usted tomado por soberbia, «Le tengo envidia», el pellizco de harina que cruje en la boca y
  «Pues ese pan se lo come él». La Fulgencia a gritos («Molinero que pregunta, harina que no
  cobra») y Barbadillo («¡Pues que coma cardo la tropa…!», «Arde paja sola») suenan cada uno a lo
  suyo.
- Las imágenes: el pétalo de amapola seco en el montoncito, las dos huellas con el talón más
  hundido junto a la cabecera, la manta remetida «para que no le picara la lana en la barba», el
  ruidito de grillo de la aldaba que no había oído nunca, el pedernal del trillo debajo de los
  riñones.
- El clímax a oscuras, contado solo con el oído. Cuando la cítola se calla, el silencio despierta
  al comisionado y no al molinero, y Eutimio salva a los de la noche haciendo de dormido lo que ha
  hecho toda la vida. Es la mejor escena de la serie hasta ahora.
- El final es un hecho y se entiende: *Molino de abajo. Sin novedad.*, la harina entre los dedos
  de los pies de Gabina, el montoncito al lado del pan, el comisionado que vuelve con su manta y el
  pedernal otra vez debajo de la espalda. No hay lección ni humo.

## 5. Veredicto

**Pasa con corrección.** La apertura hay que reescribirla, por la nota 7 del gancho: una primera
frase con molde nuevo (1). Lo demás son arreglos de frase, no de trama: cuadrar las cifras de
moliendas y crecidas (2), quitar la vela y la nariz copiadas del 06, plantar la ceja en §17 y
cortar §209 y §211 (3), y quitar las cuentas atrás (4). Con eso, y con el recorte de §115 (5) y de
las sentencias (10), debería llegar a 9.
