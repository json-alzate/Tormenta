# Revisión 1 — «Lo que cuaja» (borrador del 2026-10-23, 4.766 palabras de prosa)

Comprobaciones:

- **Palabras prohibidas: 0.** Busqué ajedrez, jaque, tablero, peón, hechicero/hechizo, conjuro,
  magia, portal, dimensión, astral, pensante, Dios, santo/santa, iglesia, misa, demonio, mate,
  tablas, torre, alfil y dama: ninguna aparece. «portón» no es «portal». Vocabulario religioso
  cercano a lo prohibido: «procesión» y «hábito» (§39), ver problema 4.
- **Nombres propios** (`grep -rn` en `src/`, sin contar este relato): Ubaldina, Anatolio, Nieves,
  Aniceto, Rudecinda, Quecán, Teodulfo, Ochica, Ruche, Jerónimo, Eduvina, Socorro Pita, Cariseca,
  la Mona, la Pintada, Tizón, Chitasá, La Hoya y laguna de Suatá aparecen 0 veces fuera de aquí.
  Chitasá solo sale en la bitácora (`estado.md`), que describe este relato. Tizón, Pintada y
  Socorro solo salen en minúscula y como palabras comunes («un tizón», «pintada de verde»,
  «socorro»). **Gumercinda choca con Gumersinda**, la vieja de la Quilla en
  `04-sin-barco.md` (9 apariciones en el texto vigente): es obligatorio cambiarla (problema 1).
  Comprobé estas alternativas y no salen en ningún sitio de `src/`: **Clodomira, Eufrosina,
  Marcolina, Teotiste**.
- **Lugares del libro 1** (Los Frailes, Pozoseco, Aguas Muertas): no aparecen. La Hoya, Chitasá y
  Suatá son nuevos. Tapa, Silla, Sal, crecida/seca/agua e «invierno» se usan como en el canon.
- **Recursos gastados:** no hay sorderas. No hay viudas ni entierros: solo se nombra de pasada
  «un velorio» (§29), y no pesa. No hay susurro a un dormido: Anatolio habla sobre la leche, con
  Ubaldina despierta. La narración es en tercera persona. No hay caracola, campana, pértiga ni
  sortija. Hay una abuela fuerte, pero no narra. No aparecen «Como tú digas» ni «Como ustedes
  digan».
- **El «no» del Páramo:** en el diálogo directo de los de Chitasá no sale nunca la palabra
  («Ni se vende ni se bota», «ni sabe por qué»). Está bien vigilado. *De pronto*, *pues sí*,
  *sumercé*, *mijita*, *ratico*, *tardecito* y *tacita* encajan con `las-ocho-sillas.md` §1.
  La ironía de «Y todos oyeron que sí» funciona: el código existe para decir que no, y el que
  escucha oye lo que le conviene. El sistema de gestos (rascarse la cabeza, servir más sopa) da
  los mejores remates del relato.
- **Lógica del recurso:** se sostiene. La abuela sale a propósito («esa mañana miraba otra
  cosa»). Su regla de colgar el queso mal dicho la incumple ella misma hoy, y la incumplió hace
  51 crecidas, cuando vendió la tanda de los tres días de noes y colgó uno solo. El lector puede
  deducir que el queso negro era el *no* para Aniceto, y eso da sentido al final. Las cuentas
  cuadran: 3 quesos a la comadre, 8 más que se reparten, 7 vendidos y 1 guardado, 34 en total.
  Las edades también: Ubaldina tiene 13 crecidas, la risa fue a los 5 y Jerónimo era «muchacho»
  hace 51.
- **Tics:** «como si» ×2, «igual que» ×3, «no era» ×1. Lo que más se repite es «despacio» ×6,
  «un rato» ×5, «miraba la candela» como gesto por defecto ×4 y «chiquita y ancha» ×2.

## 1. Notas

| Criterio | Nota |
|---|---|
| Gancho | 9 |
| Voz / personajes | 8 |
| Naturalidad | 8 |
| Sensorial | 9 |
| Estructura y ritmo | 8 |
| Final | 9 |
| Sintonía con Terrahonda | 9 |
| **Global** | **8** |

Es el nocturno más redondo de idea hasta ahora. El recurso es nuevo y se juega entero: la regla,
el accidente de la risa, la callada, la palabra, la cascada en el pueblo y el queso viejo. El
global no sube a 9 por el choque de nombre, la pista contradictoria de la «palabra redonda» y
unas cuantas explicaciones del narrador en los momentos de más tensión.

## 2. Peor pasaje

> En el Páramo un no dicho delante de testigos es un no que ya pasó, y nadie vuelve a preguntar lo que ya le dijeron que no, porque sería como meter la mano dos veces en la candela.

Está en mitad de la mejor escena del relato, el almuerzo de los Ochica, y la frena. Es una regla
que aparece justo cuando hace falta para aclarar lo que la escena ya muestra: el viejo suelta la
arepa, la madre se tapa la boca y la comadre no consigue arreglarlo. Además cierra con un símil de
refrán. «Un no que ya pasó» suena a frase hecha para la ocasión. *Propuesta:* quitarla entera.
Si se quiere dejar algo, que sea un hecho: «Nadie en la mesa volvió a preguntarle».

## 3. Problemas

### Obligatorios

1. **La comadre se llama casi igual que la vieja del 04.** «Lo había empujado ña Gumercinda Ruche»
   (§29, y en §77, §79, §85, §97, §111, §113). En `04-sin-barco.md` está la vieja Gumersinda. Es la
   misma palabra con otra ortografía, y además es una vieja del pueblo en los dos relatos.
   *Propuesta:* **ña Clodomira Ruche**, nombre comprobado y sin usos en `src/` (otras opciones
   libres: Eufrosina, Marcolina, Teotiste). Hay que cambiar todas las apariciones.
2. **La pista de la «palabra redonda» se contradice sola.** En §65 la palabra es «de las que se
   dicen con la boca redonda, la boca de soplar la sopa». En §85: «Una palabra redonda. Podía ser
   *ya*, que es la palabra del que se va.» *Ya* se dice con la boca abierta, no redonda. Ubaldina
   la descarta sin darse cuenta, y el lector atento también. *Propuesta:* que la primera conjetura
   sea redonda de verdad y no delate el *no*. Por ejemplo: «Podía ser *solo*, que es lo que dice
   el que se queda.» o «Podía ser *todo*». Deja el resto del párrafo como está, que es muy bueno.

### Recomendables

3. **Explicaciones del narrador en el clímax.** Además del peor pasaje: «y que lo decía así, con
   esas palabras, porque ya le había tocado decirlo una vez y ahora le daba igual» (§113) explica
   por qué la comadre dice la palabra. «Le salió con una voz que no era la suya, dura, sin nada de
   humo.» (§99) está bien por el «sin nada de humo», pero «una voz que no era la suya» es frase
   hecha. *Propuesta:* en §113, cortar desde «y que lo decía así» y dejar que la frase termine en
   «en lo que le quedara de vida». En §99: «Le salió dura, sin nada de humo.»
4. **La laguna copia la biblia y se pasa de símiles humanos.** «como gente parada en una procesión,
   con la cabeza gacha y el hábito de fieltro gris» (§39) calca `las-ocho-sillas.md` («frailejones
   como monjes con hábito de fieltro gris»). Además, *procesión* y *hábito* traen una iglesia que
   Terrahonda no tiene, porque «iglesia», «misa» y «santo» están prohibidas. En el mismo párrafo
   están los costales «igual que hombres castigados», y un párrafo antes las manos «como las de
   los ahogados». *Propuesta:* «como gente parada en un velorio largo, con la cabeza gacha y la
   ruana de fieltro gris», o mejor, quitar el símil y dejar «y les hablaba bajito por si acaso»,
   que es lo bueno. Conservar los costales castigados.
5. **Las manos de Teodulfo se describen tres veces.** «unas manos blancas y arrugadas en las
   puntas» (§27), «Ella sentía la mano fría y mojada cerrarse sobre la suya, larga, con los dedos
   arrugados» (§37) y «frías, mojadas, con las puntas arrugadas» (§39). La tercera vez es una
   tríada mecánica, y la frase cierra con una emoción explicada por el cuerpo. *Propuesta:* en
   §39, «en las manos de Teodulfo buscándola de noche debajo de las cobijas, y tuvo que abrir la
   boca para respirar». Así se quitan la tercera descripción y «se le cerró la garganta de tal
   manera que».
6. **«Escarcha negra» contra «No había escarcha».** En §47 se dice que la helada negra no deja
   blanco, y en §69 «La abuela volvió con escarcha negra en el ala del sombrero». Si es un
   oxímoron buscado, se lee como un descuido. *Propuesta:* «La abuela volvió con el ala del
   sombrero tiesa de frío» o «con garúa en el ala del sombrero».
7. **Una tríada de negaciones y una sentencia en la helada.** «No había escarcha. La helada negra
   no deja blanco, no cruje bajo la bota, no se ve» y «y cuando para la garúa en el Páramo es que
   algo viene» (§47). *Propuesta:* «No había escarcha: la helada negra no cruje bajo la bota.»
   Quitar la de la garúa, o dejarla como lo que siente Anatolio en los dientes.
8. **Una aclaración de más en el mercado.** «Ubaldina entregaba. Ubaldina escogía. Ella tenía las
   manos en los quesos.» (§75). La tercera frase repite lo que ya dicen las dos anteriores.
   *Propuesta:* quitar «Ella tenía las manos en los quesos.».
9. **Una imagen rebuscada que además contradice.** «pero las tazas estaban llenas de nada y la olla
   vacía» (§133). En §117 las tazas ya estaban «vacías», y «llenas de nada» es una frase de
   adorno. *Propuesta:* «pero la olla estaba vacía, y se quedó parada con el cucharón en la
   mano…».
10. **Gestos y duraciones que se repiten.** Cuatro personajes «miran la candela» como gesto por
    defecto (§11, §65, §111, §151). Sale «un rato» cinco veces, «despacio» seis y «chiquita y
    ancha» dos (§79, §87, y además «más chiquita que nunca» en §111). *Propuesta:* dejar la
    candela solo para el abuelo y la abuela. A Anatolio, que se mire las uñas negras. A la
    comadre, que mire las habas. Cambiar dos «un rato» por una medida concreta, del tipo de los
    «dos tabacos» de la callada, y quitar el «chiquita y ancha» de §87.
11. **«sal gruesa de Sal»** (§69). Es un juego de palabras involuntario. *Propuesta:* «sal gruesa
    de la que suben los arrieros», que además conecta con el arriero de la sal de Eduvina.
12. **Un detalle de lógica en la frase de Jerónimo.** En §11 se dice «en La Hoya se sabía, que lo
    que se dice encima de la leche se queda en el queso», y el propio Jerónimo subió a quejarse
    por la risa. Aun así dice «Que fueron tres días y nadie supo de dónde salían.» (§103). Se
    sostiene porque el gesto de rascarse la cabeza es el *no* del Páramo, es decir, que no va a
    contarlo. Pero si el lector no recuerda §25, lo tomará por un error. *Propuesta:* «Que fueron
    tres días y nadie dijo de dónde salían.» Con *dijo* en vez de *supo*, el gesto final se entiende
    como lo que es: que lo sabe y no lo cuenta.
13. **Un aforismo en el folclore.** «porque en el Páramo la novia que no llora el día antes llora
    toda la vida» (§17). Es bonito, pero se suma a los otros dos «en el Páramo…» que explican una
    regla (§39 y el peor pasaje). *Propuesta:* dejarlo, porque es costumbre y no moraleja, siempre
    que se quite el de §97. Así queda uno solo.
14. **Un «como si» flojo.** «como si lo tuviera todavía contra la barriga» (§129), con «sintió»
    delante. *Propuesta:* «Ubaldina pensó en el quesito que le quedaba, escondido […] con la
    rayita hacia abajo.» y cortar ahí.
15. **(Nota, no es un fallo) Cercanía temática con el 06 «Fiado».** Los dos tratan de la voz como
    algo que se vende o se come. No hay choque de nombres ni de recursos concretos. Conviene
    tenerlo presente si se publican juntos.

## 4. Lo que funciona

- La primera línea y el cierre del primer párrafo («Lo único que se sabía del queso negro era que
  no se podía vender»). Es un comienzo a lo García Márquez y gancho limpio.
- La regla contada con su accidente: la risita de los cinco años, Jerónimo que se ríe en la cara
  del cobrador, el impuesto de la sal «por irrespetuoso» y los «quesitos más serios». Humor con
  consecuencias materiales, como pide Martin.
- El código del *no* convertido en motor: Nieves sirve más sopa, «Y todos oyeron que sí», la abuela
  le sirve más sopa a la comadre, y Jerónimo se rasca la cabeza como remate de sección.
- El cuajo eterno que huele «a pies y a vinagre», el suero verde que huele a hierba, la papa helada
  que huele «a dulce, a caldo de mata», las cuarenta papas con nombre en teja y la changua con el
  pan en el fondo. Lo sensorial es concreto y propio.
- Anatolio sobre la olla, sin seña y sin dedo en los labios, y Ubaldina marcando la rayita con la
  uña: la protagonista que no supo decir que no actúa con las manos.
- La cascada de noes: el alcalde sin vela, Eduvina que pierde al novio «con un queso», el niño que
  no se baña y el hijo enfermo que se cura sin saber por qué.
- «—Ah, bueno —dijo la abuela. / Y se levantó a lavar.»
- El final es un hecho: el abuelo levanta la vista por primera vez, mira la red vacía y a su
  mujer, y «Dijo que no.» Es sorprendente e inevitable, y el lector reconstruye solo cincuenta y
  una crecidas de matrimonio.

## 5. Veredicto

**Pasa con corrección.** Global 8, y ningún criterio clave baja de 8. Son obligatorios el cambio de
nombre de la comadre (1) y arreglar la conjetura del *ya* (2). Muy recomendable quitar el peor
pasaje (§97) y la explicación de §113 (3), sacar la procesión de la laguna (4) y la tercera
descripción de las manos (5). Lo demás es pulido. Con 1–5 aplicados debería llegar a 9.
