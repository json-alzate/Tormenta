---
estado: informe
fecha: 2026-10-23
autor: reescritor frente D (no escribió ni auditó 19–24)
---

# Informe 08b — Cambios del informe 08 aplicados a los caps. 19–24

Todas las citas del informe 08 se comprobaron con `grep -F` antes de tocar nada: las 41 existían tal cual y
una sola vez. Ninguna hubo que adaptarla. Mures en el 24 y el nombre de la *Relación del bergantín Úrsula*
ya estaban hechos y no se tocaron.

## Palabras de prosa (antes → después)

Medido con `awk '/^---$/{c++; next} c>=2' ARCHIVO | sed '/<!-- BITÁCORA/,$d' | wc -w`.

| Cap. | Antes | Después | Diferencia |
|---|---|---|---|
| 19 Eulalia | 3771 | 3647 | −124 |
| 20 Otón | 3950 | 3909 | −41 |
| 21 Cornejo | 3968 | 3884 | −84 |
| 22 Vantre | 3749 | 3706 | −43 |
| 23 Néstor | 3495 | 3462 | −33 |
| 24 Eulalia | 4003 | 3953 | −50 |
| **Total** | **22936** | **22561** | **−375** |

## Por capítulo

### 19 — Eulalia: 9 cambios aplicados, 0 sin aplicar
- c.1 a c.8, todos. En el c.1 la frase queda «Lo pienso yo por él: de un capitán, y al capitán de un Sentado…»,
  y se borra la nana y la explicación del Sentado con la oreja limpia.
- Continuidad, el libro de Cirilo: «Y saca de la manga el cuaderno de la Orden y lo apunta.» (fuera el carbón
  y los trescientos años).
- Bitácora: cuaderno en vez de libro, y fuera el «sello por hacer llorar» de Rufina. Se añade la línea «Corregido».

### 20 — Otón: 7 cambios aplicados, 0 sin aplicar
- c.1 y c.2: fuera «la cola que no llega» y «No hubo eco».
- c.3: **la mano de Duarte**, ver abajo.
- c.4: la columna de platos es de loza. El plato catorce sigue siendo de barro.
- c.5: «Cuatro días más arriba» (antes «En la primera hoja»). Cuadra con el día 1 «Ratas» y los días 2–5.
- c.6: «Vantre resopló.»
- c.7: el sargento lleva un trapo en la oreja izquierda, como en el 19.
- Bitácora: venda, trapo, cuaderno y platos actualizados. Se añade la línea «Corregido».

### 21 — Cornejo: 5 cambios aplicados + 1 opcional
- c.1: fuera la cláusula que explica la paga; ahora termina en «…hasta el último nudo.»
- c.2: «Como ustedes digan» queda solo en las últimas palabras de Rueda (y en el 20).
- c.3: se borra el párrafo de la rodilla. La sección cierra en «—Me parece un ratico —dijo.»
- c.4: la lluvia de la noche nueve, ahora «que empapó el cáñamo».
- c.5: «fue cerrando el puño despacio.»
- **Opcional, aplicado:** el alférez pasa a llamarse **Fidel Villegas** (cinco apariciones en la prosa y una
  en la bitácora). Antes de cambiarlo comprobé que «Fidel Mosquera» no sale en ningún otro capítulo ni en los
  archivos de canon del libro, y que «Villegas» no se usa en `src/`.
- Bitácora: nombre del alférez. Se añade la línea «Corregido».

### 22 — Vantre: 4 cambios aplicados, 0 sin aplicar
- c.1: fuera el refrán «Nadie mira hacia arriba cuando truena» y su glosa.
- c.2: fuera «lo que dura una gota en formarse».
- c.3: **las mulas**, ver abajo.
- c.4: «que era lo que hacía mientras le llegaba el *mañana*.»
- Bitácora: no registraba la cifra de Pozoseco. Se añade una línea «Corregido» con la cifra nueva.

### 23 — Néstor: 5 cambios aplicados + 1 opcional (bitácora)
- c.1: «La pluma, que no pensaba, siguió.»
- c.2: «a Efrén» en vez de «al sordo».
- c.3: «A Néstor se le llenó la boca del sabor de cobre del agua del puerto.» (fuera el único «como si» del bloque).
- c.4: la risa ya no sale «por la nariz».
- c.5: «Hacia las tres de la madrugada».
- **Opcional, aplicado:** en la bitácora la cabeza de gigantón pasa a ser «un tuerto con sombrero de tres picos»,
  como dice la prosa (antes, «un negro de bigote»). Se añade la línea «Corregido».
- **No aplicado:** las irrupciones de Néstor en estilo indirecto libre en el párrafo del traslado. El informe
  las da como no obligatorias, y meterlas sería añadir texto.

### 24 — Eulalia: 7 cambios aplicados (8 ediciones) + 1 opcional
- c.1: fuera «lo peor que he oído… doscientas mujeres». Se queda la versión del 19.
- c.2: fuera el párrafo «La Madrina los oyó antes que nadie. Por eso nos sentó.»
- c.3: «No abro la boca. No lo he dicho nunca.»
- c.4: **el código de dedos**, ver abajo.
- c.5: **la salida**, ver abajo.
- c.6, dos cambios: «La gorda del pañolón resopla.» y «Una risa corta, que no le cambia la cara.»
- Menor: «Sin sonido, como la mañana de después en el salón,».
- **Opcional, aplicado:** «a la nodriza del diente de oro, la del niño de los Rueda, que está en el borde,»
  (son seis palabras), para que no se confunda con Engracia, la del 21.
- Bitácora: fecha de salida y origen de las señas. Se añade la línea «Corregido».

## Decisiones de continuidad

Para los cuatro choques el informe da una sola propuesta, así que no hubo que elegir entre dos opciones. Se
aplicó la de cada caso, que además es la que menos texto toca.

1. **La mano vendada de Duarte (20).** El trapo pasa a la palma **izquierda**, la del cascabel y la de la media
   luna del 13 y el 18; la derecha queda limpia. Para hacerlo bastó cambiar una línea.
2. **Dónde nace el código de dedos (20 frente a 24).** Se queda el 20, con Zenobia mandando con dos dedos en la
   cerería durante la seca de la crecida 2. Lo que se corrige es el 24: Eulalia entendió las señas «en la
   cerería, la primera semana, viendo a Rufina Mosquera enseñárselas a la Madrina junto al caldero». Lo nuevo
   del 24 sigue siendo la primera **frase entera** de palma en palma, y no se toca. «Ya tenemos veinte o treinta.
   Sirven para pedir cosas.» encaja con año y medio de uso.
3. **Las mudas salen antes del decreto (24 frente a 22).** En el 24 la salida queda «a mitad del agua, cuando
   todavía creíamos que al sur también llovía». Así va después del decreto del 22, que se firma el día 22 de la
   campaña, y antes de que lleguen al puerto en el 23, «tres semanas atrás» de la última luna del agua.
4. **Las mulas (22).** En Pozoseco quedan «novecientas y pico» (antes, setecientas y pico). Cuadra con 1.900
   − 412 − 11 a mitad de camino, menos las 300 que piden, y con las 1.100 perdidas al final (cap. 4 y bitácora).

## Comprobaciones finales
- Ninguna palabra prohibida en 19–24 (ajedrez, jaque, tablero, peón, hechicer-, hechizo, conjuro, magia,
  portal, dimensión, pensante).
- No han quedado dobles líneas en blanco donde se borraron párrafos (21, 24).
- No se tocó ningún archivo fuera de 19–24 aparte de este informe.

## Para quien escriba los caps. 25–34
- Duarte lleva vendada la **palma izquierda** (la del cascabel).
- Las mudas usan señas de dedos **desde la primera semana después de la Noche**, en la cerería. La primera frase
  entera es la del establo del 24.
- Las mudas salen de la Ciudad Alta **a mitad del agua de la crecida 4**, después del decreto.
- El alférez de Cornejo se llama ahora **Fidel Villegas**.
- Cirilo apunta en un **cuaderno** que lleva en la manga, no en un libro de trescientos años.
- Topes: «Como ustedes digan» ya está gastado (20 y la muerte de Rueda). La risa «por la nariz», una como mucho
  por capítulo. La lluvia mansa «que no limpia» ya salió en el 23. «Doscientas mujeres» como medida de lo peor
  ya salió en el 19.
