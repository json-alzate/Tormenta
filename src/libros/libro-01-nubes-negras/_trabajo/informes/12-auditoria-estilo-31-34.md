---
estado: informe
fecha: 2026-10-23
autor: auditor independiente (no escribió los capítulos). Leyó el informe 11 (modelo y problemas arrastrados),
  relatos/_trabajo/criterios.md (rúbrica y «Tics de IA»), guia-de-voces.md, _trabajo/motivos.md (incluida «El
  cielo que se carga»), _trabajo/datos-fijos.md entero, partes/04-las-coronas.md, sinopsis.md, los resúmenes
  00–34 y la prosa entera de 31, 32, 33 y 34 (las bitácoras solo para saber qué fijan). Para comprobar datos miró
  con grep partes de 01, 03, 09, 10, 11, 13, 18, 21, 23, 26, 27 y 29, y la §9 de
  shared/geografia/guerras-de-la-sucesion.md.
---

# Informe 12 — Auditoría de estilo, caps. 31–34 (cierre de la Parte IV y del libro)

> Notas de 1 a 10. Todas las citas están comprobadas con `grep -F` contra el texto actual y cada una aparece
> exactamente una vez en su capítulo (sin contar la bitácora). Cada cambio es una edición mínima:
> «cita exacta» → reemplazo. El 34, que tiene reescritura obligatoria, lleva el texto completo de las dos
> secciones que hay que rehacer. Los reemplazos cumplen las reglas duras del manuscrito: raya en los
> diálogos, ninguna palabra prohibida, nada de Dios ni santos, Eulalia sin diálogo y ninguna metáfora
> explícita de tormenta.

## Tabla de notas

| Cap. | POV | Gancho | Voz | Naturalidad | Sensorial | Cielo |
|---|---|---|---|---|---|---|
| 31 | Néstor | 8 | 8 | 8 | 9 | 8 |
| 32 | Duarte | 9 | 9 | 8 | 9 | **7** |
| 33 | Cornejo | 9 | 9 | 8 | 10 | 9 |
| 34 | Otón | 9 | 8 | **7** | 9 | **6** |

**Reescritura obligatoria: el 34** (naturalidad 7). No hace falta rehacerlo entero. Se rehacen dos tramos: la
apertura, del segundo párrafo hasta «algo sin contar.», y el parapeto, de «*No la juegues de noche.*» hasta el
final. El resto se arregla con cambios puntuales. El 32 no llega a reescritura, pero el párrafo de «nubes
negras» se cambia entero (c.17), porque es el único momento del libro que lleva el título y ahora mismo tiene
un fallo de punto de vista.

**El final cumple.** El 34 cierra con un hecho y no con una lección: una voz dice «Sube». Las lecciones
están un poco antes, en tres sitios: «La carta llegaba tarde a todo, como las cosas que se dicen bajito…»,
«No fue una idea. Fue una cosa que hizo con las manos.» y «como había temido siempre que fueran las cosas
suyas…». Hay que quitarlas para que el hecho del final pese solo.

El bloque es bueno y tiene imágenes que se quedan. Están el guarda que escribe las eses al revés y
«Es que yo salgo por debajo», y las dos mil personas que se callan «como le llega una ola a la última tabla
de un muelle». Está la llave de compuerta en lugar de corona. Están la compuerta que se queja como «el río
pensando», el «Hijo.» con el cascabel dentro y «Un farol. Toda la noche.». Están las garzas que se van sin
dar la vuelta, «—No he dicho que toque. / Néstor tocó.», el silencio de abajo «en el que no faltaba nada» y
el cascabel en el agujero del caballito, que «Cabía justo». Y están los trece platos en el suelo del
rectángulo claro, el capítulo cuarto del bergantín y el reloj al que se le vuelve a dar cuerda.

Lo que está limpio:
- No hay ninguna palabra prohibida, nada de Dios ni de santos, y no sale la palabra «tormenta».
- «como si» sale 9 veces en todo el bloque (31 ×0, 32 ×3, 33 ×2, 34 ×4).
- Ninguna risa por la nariz. La olla y la tapa no vuelven como imagen: las «ollas» del 31 y del 33 son la
  orden de retirada, «ni las ollas», que es un buen eco.
- No hay humo que no sube.
- Ningún «de repente», «escalofrío» ni «susurró».

Lo que baja las notas se repite de capítulo en capítulo:

1. **Formato: los cortes de escena siguen sin `---`.** Los cuatro capítulos separan las escenas con dos
   líneas en blanco (31 ×5, 32 ×4, 33 ×4, 34 ×5). En Markdown se juntan en una y los cortes desaparecen. Es el
   mismo problema del informe 11. Cada capítulo lleva abajo la lista de dónde hay que poner `---`.
2. **La flota sigue sin cuadrar entre el 29, el 31 y el 32.**
   - En el 31, Soledad trae a Néstor «desde la boca del Mediano, donde sesenta y cuatro barcos estaban
     fondeados en fila», y Judit pregunta en voz alta «Las de la boca del Mediano… ¿Hacen aguada o
     esperan?» / «¿Un año?».
   - En el 32, Judit dice «Sesenta y cuatro velas en la boca desde la primera hora», es decir, que llegan ese
     día.
   - Si la flota pasa toda la seca fondeada y a la vista en la boca, el «dónde» lo saben Néstor, Soledad y
     Judit. Entonces el tachón de la Mansa (30) y el papel de Eulalia (32) no sirven para nada, y Duarte no
     necesita el papel del pan.
   - Arreglo mínimo en este bloque: que nadie vea la flota en la boca antes de la primera noche del agua
     (31 c.3–c.4, 32 c.2). Es compatible con cualquier arreglo que se haga en el 29: zarpa, hace aguada y se
     va a otra parte.
   - Sigue sin contestar dónde embarcan los nueve mil del Norte. Eso es cosa del 29, no de este bloque.
3. **Datos que chocan con capítulos anteriores o entre sí.**
   - 32: la letra de Néstor «la había visto por última vez» en «Su hijo ya lo sabe». Pero en el 13 esa carta
     está «en la letra redonda de la costa» y Duarte «cree que ambas son de Candela».
   - 32: Efrén «leyó con los ojos lo que no tenía escrito por fuera», y en el 33 por fuera dice *Néstor
     Duarte*.
   - 32: Duarte escribe «Hijo.» a lápiz, y en el 33 «la lluvia empezó a correr la tinta».
   - 32: Judit dice «Al amanecer están todos dentro»; en el 33 están «para la tercera vela».
   - 33: Efrén es «el de la fonda», pero en el 31 Cornejo lo ve en el campamento, no en la fonda.
   - 33: la niebla viva de Aguas Muertas sale «la noche que mataron al regente», pero en el 21 sale la víspera
     del cruce.
   - 33: las garzas se van «valle arriba, hacia el sur». Valle arriba es el norte, donde está la compuerta.
     Las ranas se callan «de la boca del valle hacia el norte», pero el agua viene del norte.
   - 34: Otón «había encontrado la llave de la tabla puesta» en el escritorio. En el 01 esa llave queda bajo la
     sal del cajón, y en el 09 la que encuentra puesta la llave del escritorio es la lectora.
   - 34: Otón lleva «once años sabiendo» lo del torno, y son más de diecisiete. El reloj, «parado desde la
     Noche», da «su primer golpe en tres crecidas», y son seis. Además da «la hora, un golpe, el último más corto
     que los otros», que es imposible.
   - 31: «diez crecidas de tinta de humo»: son nueve.
4. **La imagen de cielo de la Parte IV se repite casi igual en dos y tres capítulos.**
   - Las «gotas gordas, separadas, una aquí y otra a dos palmos / dos pasos» salen en el 32 y en el 33, y
     vuelven al final del 33 («gotas sueltas que no terminaban de juntarse»). Además ya estaban en el 16, el 17
     y el 18.
   - La masa «baja, quieta, con bulto, apoyada en las dos lomas» del 32 vuelve en el 34 dos veces: «con el
     bulto… apoyadas en los riscos» y «con el bulto apoyado en los riscos y en las torres».
   - «más negra que lo negro» (32) y «un bulto negro contra lo negro» (33).
   - El 34 copia tal cual la fórmula de la tabla de `motivos.md`: «Negro de verdad, bajo, quieto». Es el mismo
     error que el informe 11 marcó en el 28.
   - **Lo más grave:** el 34 dice «Las nubes estaban ahí, bajas, negras», que en la práctica es una segunda vez
     de «nubes negras». La regla es una sola vez y en el 32. Se quita en el 34 (reescritura A).
5. **Calcos entre capítulos seguidos.**
   - «con una paciencia de piedra, como se mira desde una cornisa a alguien que…» sale en el 33 y en el 34 con
     el mismo molde. «paciencia de piedra» ya venía del 24 y del 30. Además, «cornisa» en la cabeza de Cornejo,
     un hombre de la estepa, es un guiño que se ve.
   - El 31 fija en su bitácora que «como dos manos que no terminan de cerrarse» no se repite, y el 33 la repite.
   - «la única raya que importa en un pilote lleno de rayas» sale en el 31 (Néstor) y en el 32 (Duarte).
   - La explicación de la letra inclinada («mirando por encima del hombro… de cuatro en cuatro») sale en el 31
     y en el 32.
   - La costra quemada del pan delata a Néstor dos veces: en el 31 lo ve Judit y en el 33 lo deduce Cornejo.
   - Néstor (31) y Cornejo (33) leen mal las rayas de las cruces de la misma manera: «de los que las
     plantaron».
   - «Rompió el lacre con la uña» sale en el 32 y en el 34.
   - «media luna» sale tres veces en el 32 y una en el 34.
   - La familia de «la leyó dos veces» sigue: «La leyó tres veces» (31) y «Lo leyó una vez. No lo leyó dos
     veces. No hacía falta.» (32), que ya es un guiño al propio tic.
6. **Explicar lo que ya se ha visto.**
   - 31: el recuerdo de la Noche cuenta otra vez el 18 entero.
   - 32: «Era todo suyo. No le llegó entero ni pulido.»
   - 32: Judit repite la raya del jinete que acaba de contar Saturnino.
   - 33: la lista «El valle viejo de crecidas. La compuerta arriba. El farol solo.»
   - 34: el resumen del libro entero («La Vela, la cola vacía, la Mesa…, las coronas, la flota, el valle»), el
     lecho de muerte del padre contado dos veces y la tos «de veinte días» cuatro veces.
7. **Aforismos al cierre de párrafo.** La parte IV pedía cuidado con esto. Los peores:
   - 31: «y lo dijeron muy bien» y «Le pareció que le sobraban palabras y que le faltaban todas».
   - 32: «No hacía falta» ×3.
   - 33: «que es la que más se parece a las otras».
   - 34: «No había otra manera de contarlo», «No había otra manera de decirlo», «Todo llega aquí. Tarde, pero
     llega», «porque el archivo no pregunta» y los tres remates de lección que se citan arriba.

---

## 31 — Néstor

**Gancho 8 · Voz 8 · Naturalidad 8 · Sensorial 9 · Cielo 8**

Abre con un detalle raro y concreto: el guarda que escribe las eses al revés y la ese de Néstor «mirando para
atrás». Enseguida viene la mejor réplica del bloque, «Es que yo salgo por debajo», que Susana recoge al final de
la escena («si esta vez va a salir por arriba o por debajo»). La partida de cuadra entre las tres Pólder hace lo
que pedía la escaleta sin decirlo. Soledad apuesta alto, Judit apuesta lo justo y Susana dice un número que
manda callar, «como se le dice a un tambor que se ha adelantado». La decisión de sonido es muy buena. Las dos mil
personas se callan «tarde y entera», el «¡Contesta!» suena «como un plato que se cae en un velorio» y las ranas
se callan «de contagio». La voz es Néstor: el oído de tamborero mide todo con compases y las manos tocan solas en
la fonda. Lo que le falta es la jerga costeña de la guía. Hay un solo «vaina» y ningún «pues» suyo (el 10 y el
23 tienen cinco cada uno). El reclutamiento de Cornejo («Duarte. Como el Sordo.» / «Como nadie.») está muy bien.
El cielo cumple: un trueno lejano, de tierra adentro, nadie mira y Néstor tampoco.

Bajan la nota la flota, que no cuadra (ver el problema 2), un recuerdo que vuelve a contar el 18 y tres remates
de aforismo. El final es buena ironía (las rayas de crecida, más altas que un jinete), pero se sostiene en una
lectura que Néstor no haría. Es un hijo de los Vados que en la primera página cuenta rayas de crecida en un pilote
y luego piensa que «serían de los que las plantaron, para alcanzarlas».

**Peor pasaje**
> «Él había estado aquí, del otro lado del agua, en el estribo de la Otra Banda, toda la noche, con el
> caballito en la mano, mirando al viejo sentado en la punta del muelle de la Aduana, en un rollo de soga, con
> algo amarillo en las orejas. Las campanas habían sonado. Las ollas, el agua, todo. Al amanecer él había
> levantado el caballito y le había hablado, sin gritar, por primera vez en la vida, y el viejo no había oído
> nada, y no había cruzado, y la niebla se lo había llevado a él. Había entrado en la ciudad *a la tarde*, como
> decía el libro del guarda, cuando ya todo había pasado, y se había ido de noche sin que nadie lo apuntara.»

El párrafo cuenta otra vez el 18 y el 25 en orden, justo cuando el lector espera el grito. Además Néstor afirma
lo que no puede saber («el viejo no había oído nada»). Con dos frases basta.

**Cambios**
1. Formato. Poner `---` en lugar de las dos líneas en blanco antes de «La casa de Susana Pólder estaba», «Dos mil personas callándose a la vez», «La fonda de los Toneleros estaba», «La carta de Ignacia llegó» y «Al Valle de las Siete Cruces se llega».
2. Flota (problema 2): «a Soledad, que lo había traído en su lancha desde la boca del Mediano, donde sesenta y cuatro barcos estaban fondeados en fila con las velas aferradas, esperando algo que ella no decía;» → «a Soledad, que lo había sacado de la goleta del correo en la boca del Mediano y lo había subido en su lancha sin decirle dónde había dejado los sesenta y cuatro barcos que mandaba;». Así encaja con el 29, donde Néstor sale en la goleta.
3. Flota, el tanteo de Judit, que se queda pero sin dar el sitio: «—Las de la boca del Mediano —dijo—. Las sesenta y cuatro. ¿Hacen aguada o esperan?» → «—Las sesenta y cuatro —dijo—. ¿Dónde hacen aguada?»; «—Hacen aguada.» → «—Donde hay agua.»; «—¿Un año?» → «—¿Toda la seca?». La respuesta de Soledad («El agua de por aquí es muy buena.») se queda y ahora funciona mejor.
4. Cuenta: «después de diez crecidas de tinta de humo» → «después de nueve crecidas de tinta de humo». Se fue a los 17 y tiene 26.
5. Susana repite al guarda: «Usted ha pasado tres veces por los puentes. Esta es la tercera entrada. Ninguna salida. Quiero saber» → «Tres entradas, ninguna salida. Quiero saber».
6. «Lo pensó sin querer pensarlo. » → fuera. «Era la Noche al revés.» se queda, que es de Néstor y es corta.
7. Peor pasaje: el párrafo citado arriba → «Él había estado aquí, en el estribo de la Otra Banda, con el caballito en la mano, mirando a un viejo sentado en un rollo de soga con algo amarillo en las orejas. Al amanecer le había hablado sin gritar, por primera vez en la vida, y el viejo no había cruzado.»
8. Aforismo: «Hubo una llave sobre una levita, y dos mil personas que no dijeron nada, y lo dijeron muy bien.» → «Hubo una llave sobre una levita, y dos mil personas que no dijeron nada.»
9. Calco con el 32, que es donde va la imagen porque es de Duarte. Además, Néstor todavía no sabe nada del guarda de una compuerta: «lo miró a él, entre dos mil, como el guarda de la compuerta mira la única raya que importa en un pilote lleno de rayas.» → «lo miró a él, entre dos mil, sin tener que buscarlo.»
10. «Escupió a un lado, al suelo, hacia la derecha.» → «Escupió al suelo, a la derecha.»
11. La familia de «la leyó dos veces»: «La leyó tres veces. A la tercera se rió, solo,» → «Cuando llegó a lo del relevo se rió, solo,».
12. Aforismo: «Le pareció que le sobraban palabras y que le faltaban todas. Lo dejó así.» → «Lo dejó así.»
13. Final (la ironía se queda y la lectura se vuelve creíble): «Pensó que serían de los que las plantaron, para alcanzarlas, y se puso a templar el tambor.» → «Pensó que serían de antes, de cuando el río era otro, y se puso a templar el tambor.» Va junto con el 33 c.6.
14. Opcional, para la voz. En la cabeza de Néstor cabe un «pues» costeño, por ejemplo en «*Dígame algo, viejo. Una vaina. Una sola. Aunque sea que me calle.*» → «*Dígame algo, viejo, pues. Una vaina. Una sola. Aunque sea que me calle.*»

**Continuidad**
- Comprobado sin choque:
  - la tercera entrada en el registro de los puentes y la de «a la tarde» (25);
  - el estribo de la Otra Banda, el rollo de soga y la cera (18), aunque en el 18 Néstor está allí «desde la 2.ª
    vela» y no «toda la noche»: con el c.7 desaparece;
  - la seña de Efrén de dos dedos y la palma, «cinco crecidas antes» (10);
  - Efrén, que lee labios aunque esté prohibido (03);
  - «tienen relevo» (23);
  - el loro callado y los músicos de la mañana sin llamar (29);
  - la carta, idéntica a `motivos.md`;
  - «cuatrocientos y pico» encaja con los 420 del 32 y del 33.
- Al Cornejo del 27 lo deja escupiendo a la izquierda bajo la ventana de Vantre. Que aquí vuelva a escupir a la
  derecha, delante del muchacho del Sordo, es coherente: ahora el que manda es otro.
- La flota: ver el problema 2 y los c.2–3.

---

## 32 — Duarte

**Gancho 9 · Voz 9 · Naturalidad 8 · Sensorial 9 · Cielo 7**

Es el capítulo mejor construido del bloque. La primera línea («La compuerta de las Tres Marías hablaba sola de
noche, y Ismael Duarte había venido a oírla.») es Duarte entero, y la última («Abrió.») es la que pedía la
escaleta. La voz es lenta, auditiva y con espacio: Duarte oye a los hombres «en barro, que es un ruido de
chupido», hablando bajo, «que es un ruido de abejas», y más tarde los oye como «ganado que se acomoda para
dormir». La decisión de sonido es de las mejores del libro. Primero falta lo que no viene («Ningún tambor.»).
Después el consejo que no llega («Una cosa pequeña y razonable que dijera *mañana*»), y lo suyo llega «como se
arma un puente con tablas que no son del mismo largo». Luego el cascabel suena una vez en la palma abierta,
«Judit levantó la vista. Efrén no, porque no lo oyó.». La respuesta en una palabra («Después de cuarenta años de
escribir de cuatro en cuatro, la palabra le salió sola…») y la orden en cuatro, «Un farol. Toda la noche.»,
cierran el arco del personaje sin explicarlo. La mano izquierda «con la media luna lisa en la palma, vacía» es la
imagen del capítulo.

**«Nubes negras», la única vez.** El sitio está bien elegido. Se las dice un guarda analfabeto que en toda su
vida no ha levantado la cabeza cuando truena, y nadie mira, «Duarte no. Judit no.». Está justo antes de abrir y
no interrumpe nada, porque el capítulo está esperando. Fallan tres cosas:
- **El punto de vista.** El narrador describe la masa negra con todo detalle y justo después dice que Duarte no
  miró.
- **La factura.** La frase acumula tics: «no era gris ni parda sino otra cosa», «que no se veía… y que, sin
  embargo, se veía», «más negra que lo negro», y la tríada «baja, quieta, con bulto», que es la fórmula de
  `motivos.md`.
- **«para nadie».** El guarda habla «para nadie» y en la frase siguiente se dirige al Maestre.

El arreglo es contar el cielo con el sentido de Duarte, el oído, y dejar las dos palabras al guarda (c.17).

Fallan además tres datos de continuidad (la letra de la carta falsa, la llegada de la flota y la hora a la que el
valle está lleno), la lógica del cuerno, que los números de Judit dejan floja, y una tanda de «No hacía falta».

**Peor pasaje**
> «El guarda era un hombre de setenta y tantos, de los de antes de los correos, que no sabía leer y sabía el
> río de memoria, y que en cuarenta crecidas en esa casa no había levantado nunca la cabeza cuando tronaba. Esa
> noche la levantó. Se quedó en la puerta, con el agua de la ruana goteándole en las alpargatas, mirando arriba,
> hacia el norte, por encima del valle, donde la Tapa no era gris ni parda sino otra cosa que no se veía porque
> era de noche y que, sin embargo, se veía: una masa más negra que lo negro, baja, quieta, con bulto, apoyada en
> las dos lomas del valle como un techo sin vigas.»

**Cambios**
1. Formato. Poner `---` en lugar de las dos líneas en blanco antes de «El papel le había llegado con el pan.», «Judit Pólder entró en la casa», «Efrén llegó a la tercera vela.» y «Llovió en la loma a la cuarta vela.».
2. Flota (problema 2): «—Sesenta y cuatro velas en la boca desde la primera hora.» → «—Sesenta y cuatro velas entraron en la boca a la primera hora.»
3. Hora, para cuadrar con el 33: «Al amanecer están todos dentro.» → «A la tercera vela están todos dentro.»
4. La lógica del cuerno. Si con el cuerno a tiempo ya se ahogan «siete mil, ocho», no se entiende por qué Duarte no da el toque. La razón tiene que estar en Vantre: «Él quizá no: va a caballo y en la cuarta columna; puede salir por la orilla de poniente si no lo cogen las cruces.» → «Él no. Va a caballo, y en cuanto vea que los fuegos se vacían y la loma se llena, entiende, y sale por la orilla de poniente antes de que llegue el agua.» Con esto, la cadena de Duarte («que con el cuerno, Vantre salía por poniente…») pasa a ser deducción y no repetición.
5. La cadena, sin la tríada final: «que si volvía, ya no había otra compuerta que abrir, ni otro valle viejo, ni otra Mansa que tachara una línea para que alguien la volviera a escribir.» → «que si volvía, ya no había otra compuerta que abrir.»
6. Saturnino, que se entienda que iba montado: «Mi padre subió a la tercera cruz con un cuchillo y marcó adónde había llegado. Más arriba de su cabeza, y él iba a caballo.» → «Mi padre fue a caballo hasta la tercera cruz con un cuchillo y marcó adónde había llegado el agua. Más arriba de su cabeza, y eso que iba montado.»
7. Judit repite lo que acaba de decir Saturnino: «Las rayas de las cruces dicen que la última vez que se abrió en el agua subió a vara y media por encima de un hombre a caballo. —Hizo una pausa—. La última vez fue hace cuarenta y una crecidas. Lo apuntó Ulloa.» → «Lo apuntó Ulloa, la última vez.»
8. Hay demasiados cuarentas: el capítulo dice cuarenta cinco veces. «Había tardado cuarenta crecidas en entender» → «Había tardado media vida en entender»; «Después de cuarenta años de escribir de cuatro en cuatro» → «Después de tantas crecidas de escribir de cuatro en cuatro».
9. «Letra redonda, de libro, de mujer que aprendió a escribir para leer a otros.» → «Letra redonda, de libro, de mujer.» La explicación no se sostiene: para leerle a otro no hace falta escribir.
10. Los sujetos se mezclan y Tomasa, que es muda, «pregunta» y «no pregunta» a la vez: «No le preguntó de dónde. No le preguntó quién. Le preguntó otra cosa, con los ojos,» → «Él no le preguntó de dónde ni quién. Ella le preguntó otra cosa, con los ojos,».
11. Choque con el 13, donde «Su hijo ya lo sabe» está en «la letra redonda de la costa» y Duarte cree que es de Candela. También se quita el calco del 31: «Era la letra inclinada de los Vados, la que se aprende mirando por encima del hombro de alguien que escribe de cuatro en cuatro, inclinada toda hacia el mismo lado como una fila de pilotes con la crecida empujando. La había visto por última vez en la cubierta de una carta falsa que imitaba a otro, seis crecidas antes, *Su hijo ya lo sabe*, y la palma se le había abierto en sangre.» → «Era la letra inclinada de los Vados, toda hacia el mismo lado, como una fila de pilotes con la crecida empujando. No la veía desde hacía diez crecidas.»
12. Guiño al tic: «Lo leyó una vez. No lo leyó dos veces. No hacía falta.» → «Lo leyó una vez.»
13. «No terminó. No hacía falta. Duarte vio que» → «No terminó. Duarte vio que».
14. Explicación: «Lo oyó entero, como no lo había oído nunca, porque nunca le había hecho tanta falta oír. » → fuera. La lista que viene detrás ya lo enseña.
15. «antes de irse» no se entiende: Tomasa no se ha ido, y la voz se fue seis crecidas antes del papel. «No vino. Nadie se la iba a traer ya. La boca que la traía estaba en una cocina de Vado Quieto, cerrada, desde hacía seis crecidas, y antes de irse le había dejado en el pan la línea que faltaba.» → «No vino. La boca que la traía estaba en una cocina de Vado Quieto, cerrada desde hacía seis crecidas, y lo único que había subido de esa cocina en toda la seca era la línea que faltaba, encima del pan.»
16. Explicar lo ya mostrado: «Era todo suyo. No le llegó entero ni pulido. Le llegó como le llegan las cosas a un hombre sin nadie al lado, y le dolió» → «Le dolió».
17. **El párrafo de «nubes negras».** El peor pasaje se sustituye entero por: «El guarda era un hombre de setenta y tantos, de los de antes de los correos, que no sabía leer y sabía el río de memoria, y que en todas sus crecidas en esa casa no había levantado nunca la cabeza cuando tronaba. Esa noche la levantó. Duarte no lo vio. Lo oyó: la tos que se le quedó a medio salir, el agua de la ruana que dejó de caerle en las alpargatas y empezó a caerle por la espalda. Y oyó lo que el guarda estaba mirando. Las gotas del tablón habían dejado de sonar a tablón. Sonaban cortas, sin el eco que en los Vados devuelve siempre el agua, como suena la voz en un cuarto lleno de ropa colgada.» La línea siguiente pasa a ser: «—Nubes negras —dijo el guarda, para nadie—. Mírelas, Maestre.» → «—Nubes negras —dijo el guarda—. Mírelas, Maestre.» Después, «Nadie miró. Duarte no. Judit no.» se queda igual. Así el lector ve las nubes solo con las dos palabras del guarda y las oye con Duarte.
18. El molde «no X: Y» delante de las gotas: «No fue lluvia. Fueron gotas. Gordas,» → «Fueron gotas. Gordas,». Este es el sitio donde la imagen de las gotas se queda; la del 33 cambia (33 c.9).
19. Doble símil: «como los faroles del Puente Mayor cuando el farolero los apaga, como alguien que desaprueba.» → «como los faroles del Puente Mayor cuando el farolero los apaga.»
20. Opcional: «media luna» sale tres veces. La última («con la media luna lisa en la palma, vacía») es la buena. En la segunda, «le había hecho en la palma una media luna lisa que ya era otra piel», basta con «le había hecho en la palma una marca lisa que ya era otra piel».

**Continuidad**
- La compuerta, la llave y el «¡Contesta!» encajan con el 31. Que Duarte oiga «*una sola, Maestre, una sola*»
  encaja con el 03 (citado igual). El papel llega a través de Tomasa, encima del pan, con el olor a vaca y la
  mancha de óxido del cencerro (30). Judit lleva «tres crecidas» desde que salió a pie de Las Pailas (27). Efrén
  tiene 23 años.
- Con el c.11 desaparece el choque con el 13. Si el autor quiere que Duarte descubra ahora que «Su hijo ya lo
  sabe» lo escribió Néstor, es una revelación nueva. Habría que prepararla en el 13 o en el 25, y no meterla en
  una subordinada.
- `guerras` §9 pone a Basterra entre los capitanes de Vantre. En los números de Judit cabe media línea,
  opcional: «Basterra va con él, en la tercera.»

---

## 33 — Cornejo

**Gancho 9 · Voz 9 · Naturalidad 8 · Sensorial 10 · Cielo 9**

Es el capítulo más físico del bloque y de los mejores del libro. El cielo trabaja como pide `motivos.md`.
Primero se van las garzas, «sin dar la vuelta que dan las garzas cuando algo las espanta». Luego el río cambia de
voz sin subir «ni un dedo» y la rodilla de Cornejo avisa de algo «que no le cabía en dos días ni en diez». Las
gotas pesan en el cuero de un tambor que no toca. La voz es Cornejo de principio a fin. Está en el «¿Qué miran,
mi capitán?» / «Lo que no se va a quedar a cenar.», en «Montamos. Irse es otra cosa.» y en «Un minero no mira el
agua. Un minero mira el techo.». La mentira que se cuenta («ningún padre hunde a su hijo… Lo repitió dos veces,
para que le hiciera efecto, como se repite un trago») es la escena de la escaleta hecha carne. Las decisiones de
sonido son el centro del capítulo. Las ranas solo se oyen cuando paran. «No he dicho que toque» / «Néstor tocó.».
El silencio de abajo es uno «en el que no faltaba nada». Y el cascabel «sonó una vez» en la palma de Cornejo,
eco exacto del 32. El final («Lo metió. Cabía justo.») es un hecho y cierra el hilo que empezó en el 10.

Fallan:
- la dirección del valle, dicha al revés dos veces;
- tres datos que chocan con el 31 y el 32 (Efrén «el de la fonda», el nombre escrito por fuera y la tinta que se
  corre en una palabra escrita a lápiz);
- dos calcos: «como dos manos…» y la «paciencia de piedra» con su «cornisa»;
- la costra del pan, usada por segunda vez;
- una explicación lógica imposible: Cornejo sabe leer «Hijo» porque se la gritaban.

**Peor pasaje**
> «En el papel había una palabra. Una sola. Cornejo no sabía leer más que números, pero esa la sabía, porque
> se la habían gritado de niño en la marca, desde la puerta de un rancho, a la hora de comer.»

Oír una palabra no enseña a leerla. Es el momento más importante del capítulo y se apoya en una razón que el
lector no se cree. El arreglo (c.16) es mejor y le saca partido a la cruz que ya está en escena.

**Cambios**
1. Formato. Poner `---` en lugar de las dos líneas en blanco antes de «Llegaron con la última luz», «La niebla subió del río», «No la vio llegar.» y «Salió al aire tosiendo agua.».
2. Dirección. Valle arriba es el norte, la compuerta: «se fueron bajas, en fila, valle arriba, hacia el sur, hacia las lomas,» → «se fueron bajas, en fila, valle abajo, hacia el sur,».
3. Aforismo: «Fue una guerra de mentira con muertos de verdad, que es la que más se parece a las otras.» → «Fue una guerra de mentira con muertos de verdad.»
4. Calco que prohíbe la bitácora del 31: «de la boca hasta la cuarta cruz, entre las dos lomas que se juntaban hacia el norte como dos manos que no terminan de cerrarse.» → «de la boca hasta la cuarta cruz.»
5. Eco de «más negra que lo negro» del 32: «era un bulto negro contra lo negro» → «era un bulto sin forma».
6. Lectura de las rayas, igual que la del 31: «y como todo el mundo había pensado que eran de los que la plantaron.» → «y como todo el mundo había pensado que eran viejas.»
7. Explicar lo ya mostrado: «El valle viejo de crecidas. La compuerta arriba. El farol solo. Los nueve mil dentro, de cuatro en fondo, mineros que no saben nadar. » → fuera. Queda «…con la rodilla antes que con la cabeza. Y la compañía de cebo en la tercera cruz, a la altura de la ola.»
8. La costra del pan ya la usó el 31 con Judit. Basta el «como nadie» con la boca torcida: «y en el campamento, delante de la tropa, había roto el pan y se había comido la costra quemada primero, como en los Vados, y Cornejo había entendido» → «y Cornejo había entendido».
9. Gotas: es la misma fórmula del 32 (ver el problema 4). «Empezaron a caer gotas. Gordas, separadas, una aquí y otra a dos pasos, que sonaban» → «Empezaron a caer gotas de las que pesan, que sonaban».
10. Choque con el 21, donde la niebla viva sale la víspera del cruce: «en Aguas Muertas, la noche que mataron al regente en su tienda,» → «en Aguas Muertas, la víspera de cruzar,».
11. Símil más de Cornejo, que es hijo de lavandera: «como sube el vapor de un caldero de tintorero» → «como sube el vapor del caldero de una lavandera».
12. Dirección, y otro farol que sobra: «Paró de golpe, de la boca del valle hacia el norte, juncal por juncal, como si alguien fuera apagando faroles.» → «Paró de golpe, juncal por juncal, de la loma de las Tres Marías hacia la boca.»
13. Cornejo no puede leer tanto en una mirada: «Cornejo vio que lo había oído, y que no iba a subir, porque arriba no había piedra, y sin piedra el tambor no se oía en el fondo del valle, y en el fondo del valle quedaban» → «Cornejo vio que lo había oído y que no iba a subir. En el fondo del valle quedaban».
14. Las dos luces. Se quita el calco del 34 y del 24/30, y el guiño de «cornisa», con un símil del que cobra y debe, que es como Cornejo mide el mundo: «Lo miraban desde muy alto, con una paciencia de piedra, como se mira desde una cornisa a alguien que está en la calle y no sabe que lo miran.» → «Lo miraban desde muy alto, sin prisa, como mira el que presta desde la puerta de la venta al que viene por el camino y todavía no sabe que le debe.»
15. Tercera vez de las gotas que no se juntan, y «de verdad, pero poco» se contradice: «Llovía ya de verdad, pero poco, gotas sueltas que no terminaban de juntarse.» → «No llovía. De vez en cuando caía una gota en el agua y hacía un anillo.»
16. Choque con el 31, donde Efrén está en el campamento y no en la fonda: «Era el correo sordo. El de la fonda.» → «Era el correo sordo. El del campamento.»
17. Choque con el 32 («Leyó con los ojos lo que no tenía escrito por fuera»). Además, así «Hijo.» queda como la única palabra: «Por fuera decía, con una letra inclinada toda hacia el mismo lado: *Néstor Duarte*.» → «Por fuera no tenía nada escrito.»
18. Peor pasaje: «porque se la habían gritado de niño en la marca, desde la puerta de un rancho, a la hora de comer.» → «porque era la que más había visto tallada en las tablas de los muertos de la marca, debajo de los nombres que no sabía leer.»
19. Duarte escribe con lápiz (32: «Sacó el lápiz»): «Se quedó mirándola hasta que la lluvia empezó a correr la tinta.» → «Se quedó mirándola hasta que se le mojó en la mano.»

**Continuidad**
- Comprobado sin choque:
  - la rodilla, el escupir a la derecha y la sordera de un oído con las muelas perdidas por el cañón (11);
  - la charretera y la paga del Sordo cosidas (21, 27);
  - los 420 (190 de la Marca) y los doscientos y pico que se salvan, como en `datos-fijos` y en `guerras` §9;
  - los nueve mil y la vela del casco (28, 32);
  - el farol solo (32);
  - el cascabel «del tamaño de una avellana» (32);
  - la carta de Ignacia deshecha en el morral (31);
  - el caballito con el agujero (10).
- `guerras` §9 cuenta «~2.000 almas de las aldeas del valle». El capítulo solo tiene «un rancho de vaqueros».
  Opcional: en el lago del amanecer, entre las cosas que flotan, poner «una cuna».

---

## 34 — Otón

**Gancho 9 · Voz 8 · Naturalidad 7 · Sensorial 9 · Cielo 6 — reescritura obligatoria (dos tramos)**

La primera línea es de las mejores del libro: «En la Ciudad Alta tronaba sin llover, y nadie miraba arriba porque
no quedaba casi nadie para no mirar.». El capítulo tiene escenas que se quedan:
- Otón cuenta las casas de la cuesta (catorce, veintiséis, dos).
- La cera raspada «con las uñas, hasta donde las uñas daban» y las 142 rayas que «se paraban a mitad de una
  cuenta».
- El torno que, al girar, hace cerrarse con cuidado una puerta dentro.
- Los trece platos en el suelo del rectángulo claro: «Silla no hay» / «No es para que coma».
- «El archivo no se equivoca. Tarda.» y «Destino, arriba».
- Las pisadas «por encima del polvo de tres crecidas pero por debajo del de una luna».
- El capítulo cuarto: «y el agua dejó de estar tibia», el eco del 12 que el lector ha esperado todo el libro.
- El reloj al que se le da cuerda.
- La quinta gárgola, de cuello de ave.
- La última línea, que es un hecho.

La voz es Otón: cuenta, mide y se corrige una vez («No lo pensó; o mejor, lo pensó después»).

Lo que lo deja en 7 de naturalidad y 6 de cielo se concentra en la apertura y en el parapeto:
- **Una segunda vez de «nubes negras».** «Las nubes estaban ahí, bajas, negras…»: el título está reservado al 32.
- **La fórmula de `motivos.md` copiada.** «Negro de verdad, bajo, quieto».
- **El cielo convertido en metáfora en boca de la gente.** «el cielo se había quedado sin voz, como las mujeres»
  es justo lo que prohíbe «El cielo que se carga».
- **Un escalofrío disfrazado.** «un frío que no venía del aire».
- **El resumen del libro entero** en una lista.
- **Remates de lección** en el parapeto («La carta llegaba tarde a todo…», «No fue una idea…»).
- **Una «torre» que se inclina** en mitad de la secuencia de la tabla, que se lee como pieza.
- **La «paciencia de piedra… desde una cornisa»** calcada del 33.
- **La tos «de veinte días»**, cuatro veces.
- **Las uñas que se rompen «casi todas las noches»**, que gastan el golpe del final.
- **Cuatro datos que no cuadran**: la llave, los «once años», el reloj «en tres crecidas» y «un golpe, el último
  más corto».

**Peor pasaje**
> «Otón había hecho la cuenta esa misma noche, en la tabla, sin mover una pieza. La Vela, la cola vacía, la
> Mesa sin nadie que la sostuviera, la mesa en un barco, las coronas, la flota, el valle. Cada paso seguía al
> anterior como sigue una pieza a otra en la secuencia que su padre le había prohibido. Y la primera pieza la
> había movido él, con regla y vela, con su nombre debajo. No había otra manera de contarlo.»

Hace la sinopsis del libro en el penúltimo capítulo, le explica al lector su propia estructura y termina con un
aforismo. La culpa de Otón se tiene que ver en un objeto, no en un índice.

### Reescritura A — la apertura

Se sustituye todo lo que va desde «Otón Grieta entró por la puerta de los Curtidores» hasta «en esa ciudad había
dejado algo sin contar.» (los párrafos 2 a 7 del capítulo). La primera línea se queda igual. Texto completo:

> Otón Grieta entró por la puerta de los Curtidores a la hora en que antes se encendían los candiles, y no se
> encendió ninguno. Contó las casas de la cuesta con la puerta abierta: catorce. Con la puerta cerrada y sin luz:
> veintiséis. Con luz: dos. En una de las dos una vieja freía algo en manteca, y el olor bajaba por el empedrado
> seco, porque las gárgolas, que en el agua tenían que estar vomitando, no tenían nada en la boca. Llevaban todo
> el agua sin nada. Las nubes estaban ahí, bajas, con la panza de una vaca preñada, y tronaban cada tanto, largo,
> por dentro, sin soltar una gota. Los aljibes de la cuesta tenían el cubo arriba, seco, con la cuerda
> enrollada, y en el brocal de uno alguien había echado un candado.
>
> Llevaba tres crecidas llamándose Casiano Berrío. Le había quedado bien. Nadie en el Páramo preguntaba por un
> hombre que jugaba por monedas bajo los arcos del cabildo de Los Frailes con unas piezas que nadie conocía;
> preguntaban por un Grieta con la uña larga, y él se las cortaba con los dientes en cuanto le asomaban. Ganaba
> poco. Perdía a propósito, a veces, para que no se acordaran de él. No tenía ideas, ni suyas ni con cola. Tenía
> jugadas. Las jugadas le llegaban como le llegan las aguas a un pozo, de abajo, lentas, sin que él hiciera nada,
> y fuera de la tabla no le servían para nada.
>
> Se había enterado de Siete Cruces por un muchacho de Pozoseco que vendía papa negra en el mercado de Los
> Frailes y que lo contaba como se cuentan las cosas que pasaron lejos: con números redondos. Seis mil de pie en
> el agua de un valle. Los de la Fragua, que no sabían nadar. Un tambor que tocó y no paró. El Sordo, que abrió.
>
> Otón hizo la cuenta esa misma noche, sin mover una pieza, desde el valle hacia atrás. La hizo hasta que dejó de
> equivocarse, o mejor, hasta que dejó de querer equivocarse, y cada vez que llegaba al principio encontraba lo
> mismo: ocho bandos secándose en el suelo del cuarto de la tabla y, debajo de cada uno, su firma.
>
> Por eso había vuelto. Necesitaba una idea. Una sola. Y la única que se le había ocurrido en tres crecidas era
> que en esa ciudad había dejado algo sin contar.

Qué cambia:
- Se quitan «negras», el bulto apoyado en los riscos (que queda para el 32) y el dicho del cielo «sin voz, como
  las mujeres» con el frío en la nuca.
- El cielo tiene un efecto práctico y raro: el candado en el brocal.
- Las uñas se rompen solo en el parapeto, y la del meñique sigue faltando por el 26.
- La lista del libro se convierte en los ocho bandos del 09.
- Sale «o mejor», que es Otón.

### Reescritura B — el parapeto

Se sustituye todo lo que va desde «*No la juegues de noche.*» (la línea suelta en cursiva, después de que tiembla
el parapeto) hasta el final del capítulo, «—Otón —dijo su padre—. Sube.». Texto completo:

> *No la juegues de noche.*
>
> Era de noche. Era la única hora que tenía.
>
> Movió.
>
> Jugó la secuencia. La de siempre, la prohibida. Pasó la jugada once, la doce, la trece, la del pajar. Llegó a
> la catorce, a la que no había llegado nunca, y en la catorce el parapeto se inclinó.
>
> La pared estaba. Piedra mojada, fría, con vetas; olor de una piedra que no ha visto el sol. Las manos no eran
> suyas: eran finas, con las uñas enteras. Abajo, muy abajo, el blanco que avanzaba quieto. Esta vez no oyó
> campanas. Desde el blanco no subía nada. Arriba sí. Arriba de las manos que no eran suyas había un borde, y en
> el borde algo que respiraba, despacio, con una tos corta al final de cada aliento, una tos que Otón había
> contado veinte noches seguidas sentado junto a una cama.
>
> Se despertó con la cara contra la tabla y las piezas por el suelo del parapeto. Tenía los dedos en carne viva.
> Las uñas que le habían crecido en el camino estaban rotas, todas, hasta la del meñique, que no tenía.
>
> Tronó.
>
> Y Otón Grieta, a quien habían criado bien, que había aprendido de niño en las rodillas de Casiano Berrío que
> nadie mira hacia arriba cuando truena, que es de mala educación y de mala suerte, que no se pregunta por qué,
> levantó la cabeza.
>
> Un relámpago sin ruido alumbró el cielo por dentro, de los riscos a las torres, y en lo que duró Otón vio que la
> veleta del Palacio de la Mesa estaba metida en él hasta el gallo. Contó, por costumbre, los segundos hasta el
> trueno. Llegó a doce, a veinte. No vino. No caía una gota.
>
> Contó las gárgolas de la torre, de noche, aunque Casiano le había dicho que de noche no se cuentan porque sale
> otro número. Le salieron cinco. La torre del reloj de la casa Grieta tenía cuatro: lo sabía desde los seis
> años. La quinta estaba en la esquina norte, en el canto del parapeto, sobre su cabeza, y tenía el cuello largo,
> de ave, que ninguna gárgola de la casa Grieta había tenido nunca.
>
> Tenía los ojos sin tallar, como todas.
>
> En los huecos de los ojos, dos luces amarillas.
>
> No temblaban. Lo miraban desde muy cerca, sin prisa, como se mira a alguien que por fin ha levantado la
> cabeza.
>
> Otón tuvo en la boca una cosa suya, la primera desde la Noche. Abrió la boca. No le salió nada. Debajo de él, el
> reloj de la torre dio once, que no era la hora de nada, y el último golpe fue más corto que los otros, como
> siempre.
>
> Y en el silencio de después le contestaron.
>
> Fue desde arriba, desde la gárgola o desde más allá, y no fue bajito. Fue con una voz que Otón conocía mejor que
> la suya, gastada, del pecho, con la tos al final.
>
> —Otón —dijo su padre—. Sube.

Qué cambia:
- Se quita el remate de lección («Lo había sabido siempre… La carta llegaba tarde a todo, como las cosas que se
  dicen bajito…»).
- «la torre se inclinó» pasa a «el parapeto se inclinó», para que no se lea como pieza.
- El cielo se ve con un relámpago mudo y se mide con la cuenta de segundos de Otón (la que usa en el 15), en
  lugar de «Negro de verdad, bajo, quieto… tan cerca que parecía que se podía tocar… el aire mismo pesaba».
- Se quitan «No había otra manera de decirlo», la «cornisa» (dos veces) y la «paciencia de piedra».
- Se quita la tríada «lo que tenía que decir, lo que llevaba siete crecidas sin decir, lo que su padre no terminó
  de decirle».
- El reloj, recién puesto en marcha, da una hora falsa contada por Otón. Así desaparece el «un golpe, el último más
  corto que los otros».
- Está debajo del parapeto y no «por encima de él».
- La tos del padre sale dos veces y no cuatro.
- La última línea no se toca.

### Cambios puntuales (fuera de los dos tramos)

1. Formato. Poner `---` en lugar de las dos líneas en blanco antes de «Subió por la cuesta de los Plateros», «El salón de la Mesa tenía», «Lázaro Quirós tenía sesenta», «La casa Grieta no tenía» y «A la torre del reloj se sube».
2. Símil gastado: «como se cuentan los días en una celda, » → fuera.
3. Cuenta. Eulalia llegó cuando Otón tenía 19 y ahora tiene 37: «Llevaba once años sabiendo que ella se había criado detrás de ese torno» → «Llevaba media vida sabiendo que ella se había criado detrás de ese torno».
4. Símil que se repite a sí mismo: «una puerta que se cerraba con cuidado, como se cierra una puerta para no despertar a nadie.» → «una puerta que se cerraba con cuidado.»
5. Orden de los hechos. El hermano ya había terminado antes de que Otón bajara: «cuando el hermano viejo terminó de poner los platos,» → «cuando arriba crujió el suelo bajo las rodillas del hermano viejo,».
6. Aforismo doble («Tarda» ya lo dice): «Todo llega aquí. Tarde, pero llega. » → fuera.
7. Calco del 32: «rompió el lacre con la uña del pulgar» → «rompió el lacre con el cortaplumas».
8. Tic: «con algo parecido a la duda.» → «sin saber qué fecha ponerle.». Es Lázaro, que fecha el papel lamiéndolo.
9. Dato: la carta estuvo asentada en el archivo desde el principio (26). Lo que tardó fue en llegar a él. «Siete crecidas había tardado en llegar desde la cama hasta el archivo,» → «Siete crecidas había tardado en llegar desde la cama hasta él,».
10. Remate de lección: «Era una cosa pequeña y suya, como había temido siempre que fueran las cosas suyas cuando por fin las oyera.» → «Era una cosa pequeña y suya.»
11. Calco de «media luna» (32), y de paso se ata al 26: «con una media luna de uña amarillenta envuelta en un pedazo de papel de estraza.» → «con la uña larga del meñique envuelta en un pedazo de papel de estraza.»
12. Tercer aforismo del archivo: «porque el archivo no pregunta, » → fuera.
13. Choque con el 01 y el 09: «donde una noche de la seca primera había encontrado la llave de la tabla puesta como si alguien la hubiera dejado ahí para él, no había nada.» → «no había nada.»
14. El lecho de muerte, contado por segunda vez en el capítulo (ya está en el archivo): «En el palacio, en el agua de la crecida primera, se había sentado veinte días junto a otra cama, oyendo respirar a su padre, contando las respiraciones, y la última noche su padre le había cogido la muñeca y le había dicho que no había dicho nada suyo en veinte años, y que quería decirle una cosa, y no la había dicho. » → fuera. Queda «Se sentó en el sillón. Otón se tocó el capote…».
15. Reloj. Está parado desde la Noche, en la crecida 2, así que son seis crecidas. Además se quita la lección: «dio su primer golpe en tres crecidas, tac, y el siguiente, tac, con un eco pequeño en el tac siguiente. No fue una idea. Fue una cosa que hizo con las manos.» → «dio su primer golpe en seis crecidas, tac, y el siguiente, tac, con un eco pequeño detrás.»

**Continuidad**
- Comprobado sin choque:
  - Lázaro tiene 62 (55 + 7) y la carta coincide letra por letra con `motivos.md`;
  - la carta reaparece «en el agua pasada» después de que la sacaran «las que barren» (26);
  - el libro del barco estaba cerrado «con la cinta verde dentro» (26);
  - los 41 escalones;
  - las pesas de piedra (12);
  - la gárgola de cuello de ave que falta en el prólogo;
  - «Casiano Berrío» en el libro del paso (26);
  - «Seis mil» encaja con los ~6.500 de `guerras` §9.
- «Destino, arriba» anticipa el «Sube». Funciona como eco y no como spoiler, porque el lector lo lee como un
  chiste seco de Otón. Se queda.
- Que Eulalia estuvo en la casa (las pisadas y el capítulo cuarto) no se dice, y está bien. Encaja con el 30:
  la red de mudas sabe que él anda en los Tres Hermanos.

---

## Resumen para quien aplique

- **Primero:**
  - la reescritura A y la B del 34;
  - el c.17 del 32 (el párrafo de «nubes negras»);
  - la flota (31 c.2–3, 32 c.2);
  - los choques de datos (32 c.11; 33 c.16–19; 34 c.13).
- **Después:** los calcos (31 c.9, 33 c.4, c.14, c.9) y los aforismos.
- **En los cuatro:** los `---` de las pausas.
- **Fuera de este bloque:** el 29 todavía tiene que decir adónde va la flota durante la seca y dónde embarcan los
  nueve mil.
