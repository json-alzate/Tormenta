# Revisión 2 — «El de verdad» (nocturno 02)

Revisor independiente. Primero leí el relato entero (`borrador-2`, unas 5.170 palabras de prosa) sin mirar nada más. Después leí la revisión 1 y su aplicado.

## 1. Notas

| Criterio | Nota |
|---|---|
| Gancho | 9 |
| Voz / personajes | 9 |
| Naturalidad | 8 |
| Sensorial | 9 |
| Estructura y ritmo | 8 |
| Final | 8 |
| Sintonía con Terrahonda | 8 |
| **Global** | **8** |

Es un relato de verdad, no un ejercicio. La abuela habla poco y dice «mija» y «ese». El padre es ruidoso y tierno a la vez («mi pan, mi pan de sal»). Don Wenceslao cuenta en panes, escupe de lado y jura por las Ánimas. La madre dice «ajá». Sinforosa no tiene dientes y dice la ironía justa. El consejo sigue la biblia: se dice a un dormido, en las pausas, empujando lo que él mismo dijo («Le dije lo que él mismo había dicho»), y la cola va tuteada. El clímax («¿Ya amaneció, mi pan?») es lo mejor de la serie. Palabras prohibidas: 0. «Como si»: 0. Ningún personaje coincide con el libro 1 ni con el nocturno 01: lo comprobé con `grep -rw` nombre por nombre.

**Problema de regla que no se vio.** El aplicado da por buenos Puerto Candela y Las Pailas porque son «geografía». Pero Puerto Candela es una de las cuatro Sillas mayores y ciudad POV del libro 1 (caps. 8, 23, 25…), y Las Pailas es el escenario del cap. 27. En el nocturno 01, la revisión 2 quitó Hollín por la misma razón. Las regiones (la Costa, el Páramo, la Isla), la Tapa y las crecidas pueden quedarse: dan el mundo sin traer escenas del libro. Las ciudades, no.

## 2. El peor pasaje que queda

> Pensé muchas cosas ese día y no me acuerdo de casi ninguna. […] *si se lo digo y no se va*. Me acuerdo también del golpe contra la puerta, uno solo, y del hueso del caldo envuelto en una hoja, rozándole la cara a mi mamá, y ella mirando la puerta.

Las dos cursivas valen, sobre todo «que no pensé con la boca porque no quería oírmela». La última frase, en cambio, le resume al lector los motivos justo antes del clímax. El golpe y el hueso ya están contados y pesan solos. Repetirlos aquí convierte en argumento lo que era memoria. Además viene justo después de la mejor línea del tramo («No me dijo que era la cebolla»).

## 3. ¿Se notan los parches?

La mayoría están bien cosidos:

- **El ojo ciego en lugar del oído** es el mejor arreglo de todos. «Seguía mirando la puerta con los dos ojos abiertos» y «¿Desde cuándo está ahí?» enseñan la ceguera sin nombrarla. La despedida por el lado que ella no ve gana un sentido que antes no tenía.
- **«Al que hace ruido no se le contesta, mija. Se le espera»** ya suena a ella, no al cap. 9.
- **«A mí nadie me enseñó»** es limpio.
- **«Esa noche, desde la cocina, no se supo cuándo echaban leña»** cierra la sección como debe.

Se notan tres:

- **La cuenta de la apertura.** «De dos me enteré después. A otro lo vi irse en una sola mula. Del último lo supe todo desde la primera noche.» suena a inventario hecho para que la cuenta cuadre. La última frase sobra y además no es cierta: el plan no lo supo desde la primera noche. Por la misma cuenta existe «No le pregunté por el otro. Supe después…». Se sostiene, pero es contabilidad.
- **El final sigue sobrerrimado.** Los ecos se movieron al penúltimo párrafo, pero no se quitaron. Natividad vive en la casa del pozo, «que fue de mi madre», tiene un marido cocedor del turno de noche, viene los domingos por las sobras, se sienta con las manos en las rodillas y dice ajá: son cinco ecos de la madre, no uno. La última línea es buena y es un hecho, pero el lector la ve venir dos frases antes. Con dos ecos (cocedor de noche y «ajá») basta.
- **«La mañana de la recua le devolví…»** sigue retrocediendo en el tiempo después de «Esa noche…». Es menor y puede quedarse.

## 4. Arreglos finales

1. «a dos días de mula de Las Pailas» / «de Las Pailas seguían» / «había llegado de Las Pailas» → «Cuajadero» en los tres sitios (0 apariciones en `src/`). **Obligatorio.**
2. «para Puerto Candela» / «con una recua a Puerto Candela» / «en la playa de Puerto Candela» → «para el puerto» / «al puerto» / «en la playa del puerto». **Obligatorio.**
3. «Del último lo supe todo desde la primera noche.» → borrarla («al último se lo saqué yo» ya lo dice).
4. «Me acuerdo también del golpe contra la puerta, uno solo, y del hueso del caldo envuelto en una hoja, rozándole la cara a mi mamá, y ella mirando la puerta.» → borrarla.
5. «Los domingos viene a llevarse las sobras, se sienta con las manos en las rodillas y dice ajá a todo.» → «Los domingos viene a llevarse las sobras y dice ajá a todo.»
6. «Mi hija Natividad vive en la casa del pozo, que fue de mi madre.» → «Mi hija Natividad vive en la casa del pozo.»
7. «La recua salió el jueves antes de la luz, si se puede decir así de un sitio donde la luz no sale de ninguna parte.» → «La recua salió el jueves antes de la luz.» (es la tercera vez que se explica la luz sin sombra).
8. «Y ellos después lo decían en voz alta» → «Y los hombres después lo decían en voz alta» («ellos», justo después de la viuda y el cuñado, no se sabe a quién se refiere).

## 5. Veredicto

**Pasa.** Global 8: gancho 9, voz 9, naturalidad 8, final 8. Los arreglos 1 y 2 son obligatorios, porque tocan la regla de no usar lugares del libro 1. Los arreglos 3 a 6 quitan el último resumen y el exceso de rima del final; con ellos, el final sube a 9. No hace falta otra ronda de revisión: con los ocho arreglos aplicados, el relato queda terminado.
