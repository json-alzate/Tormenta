# Revisión 1 — 03 «Toque en seco»

Revisor independiente. Leí el relato entero (≈4.900 palabras), `criterios.md`, `estilo.md` y, para comparar, los nocturnos 01, 02 y 04.

**Comprobaciones.** Palabras prohibidas: ninguna. Tampoco hay religión: «angelito», «velorio» y «velas» son costumbre, no culto. Nombres, comprobados con `grep -rlw`: Clímaco, Cardona, El Guamo, Rafael, Pepa Henao, Ramírez, Otilia, Zuluaga, Higinio, Toro, Saturia, Arcesio, Bedoya, Etelvina, Salas y Sixto dan 0 en `src/libros/` y en los otros relatos. «La Quiebra» solo aparece en `estado.md`, en el registro de este mismo borrador. Sierra Verde y Cañada son Sillas, y la Costa es una región: valen. La Concordia sale una vez, como marca de época. No repite recursos de los otros: ni balsero sordo, ni niña con abuela, ni narradora vieja.

## 1. Notas

| Criterio | Nota |
|---|---|
| Gancho | 8 |
| Voz y personajes | 9 |
| Naturalidad | 8 |
| Sensorial | 9 |
| Estructura y ritmo | 7 |
| Final | 8 |
| Sintonía con Terrahonda | 8 |
| **Global** | **8** |

## 2. Peor pasaje

> La seña no la había pensado. Arriba, con la cuerda en la mano, se dio cuenta de algo que en treinta y una crecidas de oírlo no había notado: que una campana tiene una sola nota, y que lo que él cantaba por la nariz delante del espejo, al pasar al bronce, se quedaba en los puros golpes y en lo que había entre golpe y golpe. Las notas se perdían. Quedaba el modo de espaciarlas.

Es el momento de más tensión del relato: ella acaba de dar los cincuenta y tres golpes de la cuenta. Y justo ahí el narrador para a explicar cómo funciona una seña. Además, la explicación no se sostiene. Otilia oyó treinta y una crecidas de toques, ya le tocó la seña a Clímaco y en la cocina reconoció los siete golpes al instante. No tiene nada que descubrir. Y «La seña no la había pensado» choca con el «Vamos», que se lee como una decisión ya tomada. El cierre «Las notas se perdían. Quedaba…» suena a sentencia.

## 3. Problemas, por prioridad

1. **Edades y años de oficio que no cuadran (obligatorio).** Etelvina dice «Teníamos quince crecidas» y que a Clímaco «le dio miedo que el concejo lo bajara del árbol». Pero Clímaco murió con 61 y tocó «treinta y una crecidas», así que empezó a los 30. Etelvina tiene 53 («tres y cincuenta y tres», y 64 en la coda): no pudo tener quince a la vez que él. Hay otra grieta: «Etelvina era viuda desde joven», pero Arcesio, hijo de Bedoya, tiene 19, así que nació cuando ella tenía 34. *Propuesta:* «Yo tenía quince crecidas, y él le cargaba la cuerda al viejo campanero», y cambiar «que el concejo lo bajara del árbol» por «que el concejo los bajara». Y en vez de «viuda desde joven», poner algo concreto: «viuda desde que Arcesio gateaba».
2. **Moneda que no es del canon (obligatorio).** «Cuatro reales» (dos veces). En Terrahonda se paga en cuartillos y sellos (`datos-fijos.md`). *Propuesta:* «Doce cuartillos».
3. **El peor pasaje (obligatorio).** *Propuesta:* dejar «La seña no la había pensado» y saltar directo a «Tocó los siete, ligeros, juntos…». Si se quiere conservar la idea, basta con media frase: «una campana no canta; espacia».
4. **El pensamiento repite lo que el lector ya entendió.** «*Era esta. Todo el tiempo era esta, la que me grita cañadera desde la otra orilla.*» Unas líneas antes, «creyéndose la una» ya lo dice todo. *Propuesta:* dejar solo «*Era esta.*» o quitar la cursiva entera.
5. **El café vendido en flor se explica tres veces.** Lo cuenta el narrador al llegar la recua, Otilia lo piensa entero en el corredor («que había que recoger en el agua, grano por grano, y que si no se recogía lo cobraba la casa de comercio con la finca»), y Etelvina lo repite («el agua entera es la cogida»). *Propuesta:* recortar lo que piensa Otilia a una sola línea («Pensó en el café de Etelvina, sin nadie que lo cogiera») y dejar que lo pelee Etelvina.
6. **Lo de Saturia se dice dos veces.** «Saturia no se había equivocado con el agua desde que la conocían», y luego Etelvina: «Saturia con el agua no se equivoca». Lo de «ronca» también se repite: en la tienda y en el relato de Sixto. *Propuesta:* quitar la del narrador, porque Etelvina lo dice mejor, y el segundo «con la voz ronca». Las mujeres roncas en la quebrada bastan como guiño.
7. **Una emoción nombrada.** «Lo dijo sin maldad, y eso fue lo peor.» *Propuesta:* «Lo dijo sin maldad.» El resto lo hace Otilia con lo que no dice.
8. **Sentencias del narrador.** «…le daba un pescozón sin decirle por qué, porque eso no se explica.» / «que era como irse sin nombre» / «como se repite lo que dice el único que sabe de una cosa». Por separado son de García Márquez; juntas, en las dos primeras páginas, se notan. Hay 11 «porque» que explican causas. *Propuesta:* quitar «porque eso no se explica» y una de las otras dos.
9. **Repite la cifra.** «Treinta y una crecidas» sale 6 veces y «treinta crecidas», 3. La corrección a Higinio («—Treinta y una.») es buena, pero pierde fuerza con tanta repetición. *Propuesta:* dejar 3 o 4, entre ellas la de Higinio y la del final.
10. **Tramo lento al principio.** Antes de que muera Clímaco hay unas 900 palabras sobre la campana: la subida, la torre que no se hizo, el tablado, las tres partes del toque, las señas y las reglas. Todo sirve, pero el párrafo de la historia de la campana se puede quitar en un tercio (la parihuela, los once días, el concejo). Que quede el higuerón tragándose el yugo.
11. **El arranque usa el mismo molde de la serie.** «X hizo su oficio durante N crecidas, y en ese tiempo… menos uno» es la misma estructura del 01 («se calló una sola cosa por dinero») y muy parecida a la del 04 («Lo único que no se vendió…»). En este relato funciona, pero en la colección se nota. *Propuesta:* romper la sintaxis. Por ejemplo, empezar por la campana dentro del árbol o por la tarde de los frijoles, y dejar «menos a uno, que fue él» para más adelante.
12. **Un problema físico.** El badajo golpea por dentro, así que la mancha pulida está en la cara interior del labio. «Pegó la mejilla a la mancha pulida» pide meter la cabeza bajo el bronce. *Propuesta:* una palabra basta («metió la cara bajo el labio»), o poner el golpe por fuera.
13. **Arcesio tarda sin motivo.** El toque fue pasada la medianoche, y El Guamo queda a dos horas, pero él llega «cerca del mediodía». Se puede leer como duda, porque «la seña no es de ella», pero no hay ninguna marca. *Propuesta:* algo mínimo, como «Arcesio llegó cerca del mediodía; Sixto dijo después que lo habían visto sentado en el recodo desde el amanecer».
14. **Imagen copiada de la biblia.** «Los nidos de las oropéndolas como medias puestas a secar» es literal de `las-ocho-sillas.md`. No está prohibido, pero no es del relato. *Propuesta:* poner un detalle propio, o dejar solo los nidos colgando, sin el símil.
15. **Anáfora doble.** «No sabía si era él o era la trilla. No sabía tampoco si era el bronce o su propia sangre.» Lo del bronce o la sangre vuelve más adelante («el zumbido, o la sangre»). *Propuesta:* quitar la segunda frase.

**Recuento de tics.** «Como si»: 0. «No era X, sino Y»: 0; lo más cercano es «no había sonado a Clímaco. Que había sonado a trilla», y está justificado porque es habla referida. Tríadas: unas cinco, casi todas con un detalle raro que las salva («y una alpargata sola»). Sentencias al cierre: 4 (puntos 2, 7 y 8). Emociones nombradas: 2 o 3. Dos puntos teatrales: aceptables.

## 4. Lo que funciona

- **Las voces se distinguen de oído.** Otilia trata de usted a todo el mundo, hasta a las gallinas, y habla «de un tirón». Etelvina vosea con fuerza («¿Vos te creíste eso?», «el desgraciado»). Higinio tiene «digo yo». Sixto, «Que le salió bonita».
- **Las imágenes no se olvidan:** la campana tragada por el higuerón, los frijoles en fila con las gallinas detrás, la gota de sangre en la espuma, el polvo rojo que tiñe de rosado la ropa tendida, el agua que se va secando en la olla mientras hablan.
- **Lo que se planta, se cobra.** El campanero no mira la campana, y ella mira la lámpara. Sobre «la campana se queda con el último», Etelvina dice que es mentira, y después Otilia no pega la mejilla al bronce. Truena y nadie levanta la cara.
- **El giro está bien guardado.** La seña de la otra, y la esposa es la única que sabe la vuelta del final.
- **El humor seco:** «se había muerto un rato… se le estaba enfriando el café». Y «—¡Pero mirá cómo venís!» es un final de escena perfecto.
- **El diálogo con Arcesio funciona.** «La seña no es de ella. / —Era.» se apoya en algo ya plantado: las señas retratan al muerto y esta no se le parece a nadie.
- **La coda es un hecho:** tres golpes, sesenta y cuatro de cuenta, y sin seña. No se adivina y no da lección.
- **Terrahonda sin explicarla:** las crecidas, los muertos enterrados de pie, no mirar arriba cuando truena, las mujeres que cantan en la quebrada, el café vendido en flor.

## 5. Veredicto

**Pasa.** Global 8: gancho 8, voz 9, naturalidad 8 y final 8, ninguno por debajo de 7. No hay que reescribir, pero sí hacer una pasada de corrección. Los puntos 1, 2 y 3 son obligatorios: los dos primeros por coherencia y por el canon, y el tercero porque frena el clímax. Recomiendo los puntos 4 a 9, que quitan las explicaciones repetidas y suben estructura y ritmo a 8. Del 10 al 15 es pulido. Después, una segunda revisión rápida para confirmar.
