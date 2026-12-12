# Aplicación de la revisión 1 — «Lo que cuaja»

Hice ediciones quirúrgicas sobre el borrador del 2026-10-23 y mantuve `estado: borrador`. La
trama, la voz y el final no cambian.

**Medidas finales** (prosa sin front-matter, `awk 'NR>5' | wc -w`): **4.624 palabras** (antes,
4.766). Palabras prohibidas: **0** (también «procesión» y «hábito»: 0). «como si»: **1**, la papa
«como si la hubieran escaldado».

## Peor pasaje (§97)

Lo quité entero: «En el Páramo un no dicho delante de testigos es un no que ya pasó, […] como meter
la mano dos veces en la candela.» Tampoco puse la alternativa «Nadie en la mesa volvió a
preguntarle», porque justo después la madre y el padre le hacen otras preguntas a Teodulfo y se
habría contradicho. Ahora la escena va así: «El viejo Ochica soltó la arepa. La mamá de Teodulfo se
tapó la boca. Teodulfo se quedó mirando su plato…»

## Obligatorios

1. **Gumercinda → Clodomira.** Cambié las 9 apariciones («ña Clodomira Ruche», «ña Clodomira»).
   Con `grep -rn` en `src/`, «Clodomira» solo sale en este relato, en la revisión y en la bitácora
   `estado.md`, que propone el cambio. No queda ningún «Gumer».
2. **La conjetura de la palabra redonda.** «Podía ser *ya*, que es la palabra del que se va.» →
   «Podía ser *solo*, que es lo que dice el que se queda.» Es redonda de verdad y no delata el *no*.
   No toqué el resto del párrafo.

## Recomendables

3. **Explicaciones en el clímax.** §99: «Le salió dura, sin nada de humo.» En §113 corté desde «y
   que lo decía así…». Ahora la frase termina en «en lo que le quedara de vida. Y la abuela, que la
   oyó, le sirvió más sopa.»
4. **Laguna, procesión y hábito.** Quité el símil, como proponía la segunda opción: «entre los
   frailejones, que en esa ladera eran tan altos y tan quietos que uno les hablaba bajito por si
   acaso.» Conservé los costales «igual que hombres castigados» y las manos «como las de los
   ahogados».
5. **Tercera descripción de las manos.** «…en las manos de Teodulfo buscándola de noche debajo de
   las cobijas, y tuvo que abrir la boca para respirar.»
6. **Escarcha negra.** «La abuela volvió con el ala del sombrero tiesa de frío y se sentó en su
   sitio.»
7. **Tríada de negaciones y sentencia de la garúa.** «La garúa había parado a medianoche. No había
   escarcha. La helada negra no deja blanco: cae derecha de la Tapa sin hacer ruido y se mete en la
   mata.» No usé exactamente la propuesta («no cruje bajo la bota»). Dejé «no deja blanco» porque el
   final lo necesita: «otra helada, pero de las blancas, de las que se ven y crujen». Quité la
   sentencia de la garúa; Anatolio ya la siente en los dientes.
8. **Mercado.** Quité «Ella tenía las manos en los quesos.» Ahora termina en «Ubaldina entregaba.
   Ubaldina escogía.»
9. **Tazas llenas de nada.** «Nieves se levantó a servir más sopa, pero la olla estaba vacía, y se
   quedó parada con el cucharón en la mano…»
10. **Repeticiones.**
    - *Candela:* ahora solo la miran la abuela (§11) y el abuelo (§151). Anatolio (§65): «La miró
      mientras al abuelo se le caían dos virutas, con los ojos pequeños y colorados […], y luego
      volvió a mirarse las uñas.» Eso enlaza con §55, donde ya se mira las uñas negras. La comadre
      (§111): «Se sentó, puso las habas en el suelo y se quedó mirándolas.»
    - *Un rato:* cambié o quité dos. En §65 puse la medida de las dos virutas. En §133: «Ña Rudecinda
      se quedó mirando a su nieta, con la cara redonda quieta…» Dejé a propósito los dos «un rato
      largo» de rascarse la cabeza (§25 y §107), porque se hacen eco: es el gesto del *no*. También
      dejé el «un rato» del final (§155).
    - *Despacio:* quité cuatro. En §13: «la cuchara se le fue resbalando a lo largo de la ruana». En
      §55 lo quité detrás de «con el calor». En §97 quité «despacito». En §125: «La abuela asintió
      como quien oye que va a llover.» Conservé «revolvió despacio en cruz», el «muy despacito» de
      don Jerónimo (es su manera de pedir) y los dos «se la tomaba/tomó despacio, soplando» de la
      changua (§147 y §151), que se repiten a propósito.
    - *Chiquita y ancha:* lo quité de §87. Ahora dice «La comadre pagó y se fue inclinando la cabeza
      a todo el que la saludaba.» Dejé la presentación (§79) y «más chiquita que nunca» (§111).
11. **«sal gruesa de Sal».** «y salando por encima con la sal gruesa que suben los arrieros.»
12. **Lo que dice Jerónimo.** «Que fueron tres días y nadie dijo de dónde salían.»
13. **Aforismo de la novia (§17).** Lo dejé, como proponía la revisión: es costumbre, no moraleja,
    y ya no están ni el «en el Páramo…» del peor pasaje ni el de la garúa.
14. **«como si» de §129.** «Ubaldina pensó en el quesito que le quedaba, escondido desde el
    miércoles en la troja, entre la papa de semilla, envuelto en su hoja de frailejón con la rayita
    hacia abajo.»
15. **Cercanía temática con el 06.** Es una nota, no pide cambios. No hice nada.

## Lo que no toqué

No cambié los tres «igual que» (el humo por las rendijas, los costales, inclinarse para oler la
leche). Son pocos y están repartidos, y la revisión no proponía cambiarlos.
