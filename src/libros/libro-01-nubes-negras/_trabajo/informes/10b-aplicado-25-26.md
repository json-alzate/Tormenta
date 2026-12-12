---
estado: informe
fecha: 2026-10-23
autor: reescritor frente D (no escribió ni auditó 25–26)
---

# Informe 10b — Cambios del informe 10 aplicados a los caps. 25–26

Antes de tocar nada comprobé con `grep -F` todas las citas del informe 10: existían tal cual y una sola vez.
El cambio 10 del 26 (el libro del barco) ya estaba hecho y no lo toqué.

## Palabras de prosa (antes → después)

Medido con `awk '/^---$/{c++; next} c>=2' ARCHIVO | sed '/<!-- BITÁCORA/,$d' | wc -w`.

| Cap. | Antes | Después | Diferencia |
|---|---|---|---|
| 25 Duarte | 4007 | 3796 | −211 |
| 26 Otón | 3898 | 3933 | +35 |
| **Total** | **7905** | **7729** | **−176** |

El 26 crece por los arreglos de verosimilitud que pidió el coordinador. Ya pasaba antes del techo de su
objetivo (3800) y sigue dentro del margen de la guía (2.500–4.500).

## 25 — Duarte

**Reescritura obligatoria (la noche en la casa), aplicada y retocada.** Partí del texto del informe y le
cambié esto:
- Fuera la regla de la comadre, «Nadie le había dicho *como tú digas*…», el «Lo había sabido siempre…», la
  cara amable (calco del 13) y el párrafo que sacaba la conclusión («El silencio del pasillo había estado
  en él…», «No había otro debajo»).
- Para que la carta haga el trabajo, Duarte la lleva hasta la puerta de la cocina. Tomasa amasa de espaldas
  y no lo oye llegar, por las suelas de corcho. En la tabla de amasar, junto a la harina, queda «un sitio
  limpio del tamaño de una carta». No se la deja. Vuelve, la quema en el plato de la costra, y «En la cocina,
  el golpe de la masa no se detuvo.»
- Se queda la frase de Duarte «Ella podía leerla. No iba a poder contestarle. Y él, aunque ella pudiera, ya
  no le iba a creer ni el sí ni el no.», en tres frases cortas.
- El cierre es auditivo: se vuelve a tapar las orejas, como al principio de la sección, y busca «a otro que
  hubiera querido contestarle al muchacho». Después, la pértiga.
- El orden se mantiene: el papel sin eco, la orden igual, el pasillo, la carta, la masa, la quema y la
  pértiga.

**Cambios 1–8: los ocho aplicados.**

| Cambio | Qué queda |
|---|---|
| c.1 | «con la crecida en lo alto,» |
| c.2 | Fuera «desde hace cinco Maestres» |
| c.3 | La Tapia del Tuerto, en la prosa y en la bitácora |
| c.4 | «sin frente» |
| c.5 | Efrén |
| c.6 | Fuera «Fue un gasto» |
| c.7 | «Venían a la plata. Quemaron lo que no podían cargar.» |
| c.8 | «pasada la medianoche» y «antes del gallo» |

**No aplicados:**
- Menor del delantal: el informe lo deja como gesto de Tomasa, así que se queda.
- Menor «Ahora sí te lo digo»: el informe lo deja a juicio del coordinador y no me dieron instrucción. Se
  queda.

**Bitácora:** quité «cinco Maestres» y «Fue un gasto», puse la Tapia del Tuerto, añadí la imagen del sitio
limpio en la tabla y la línea «Corregido 2026-10-23 (informe 10)».

**Resumen 25:** cuenta la carta llevada a la cocina y quemada, y ya no dice «Fue un gasto».

## 26 — Otón

**Aplicados del informe:**
- c.4: «partida a ras de la carne».
- c.5 a c.9 y c.11.
- c.2: adaptado (ver abajo).
- Los cuatro menores: el borde de la mesa «cuatro veces», sin el «leyendo», los partos en «la cuesta de los
  Curtidores» y la tríada de la confesión, que queda en dos.

**Verosimilitud del giro (decisión del coordinador), con ediciones mínimas:**
- **Por qué sube al paso.** Después de «Todos tenían la uña» va un párrafo nuevo: «En Yunque no estaba el
  Martillo. Lo decían en todas las ventas de la falda: estaba en Sal, desde el principio del agua, cercando
  las salinas de Las Pailas, del otro lado del Páramo. Otón corrió el dedo por el mapa desde Yunque hasta el
  paso de los Tres Hermanos. Tres días más.» Cuadra con el 27 (Las Pailas, principio del agua de la 5), con
  el mapa (Sal al oriente del Páramo; los Tres Hermanos entre Yunque y Los Frailes) y con los diecinueve
  días (la noche 16 la pasa en la falda).
- **Cómo lo reconoce la vieja, y la geografía.** Antes la fila ya había pasado de largo y la vieja no podía
  tomarle la mano en la casa de guardia. Ahora:
  - la fila se detiene en la puerta de la casa de guardia «para que el sargento la contara»;
  - Otón sube a lo largo de la soga «con la mano derecha en la pizarra», y así la uña queda a la vista;
  - viene diciendo la frase «sin voz, moviendo solo los labios».

  «Lo miraba a la boca» y «Tenía la frase en la boca» se entienden solos, sin explicar nada.
- **«De cuajo» y la media luna** casan con «a ras de la carne».
- **El final.** La versión del informe, en el punto de vista de Otón: «Otón se metió el pan en la boca y pasó
  por delante de la puerta de la casa de guardia. La lluvia se había llevado *Grieta*. Quedaba *mil*.» Se
  conserva el hecho (el nombre se borra y queda el precio) y no hay ninguna ese que subir.

**No tocados (por decisión del coordinador):**
- c.10, el libro del barco: ya estaba arreglado.
- La carta de Eustaquio: sigue sin estar en el arca.

**Bitácora:**
- La cuenta de partos pasa a ser la de los Curtidores.
- Vantre está en Sal.
- El paso se abrió la crecida pasada.
- La fila se detiene. La vieja lo reconoce por los labios y por la uña, y se la parte a ras de la carne.
- Nuevo final del bando.
- Se añade la línea «Corregido 2026-10-23 (informe 10)».

**Resumen 26:** actualizado con los mismos hechos.

## Para el coordinador

- `datos-fijos.md` (cap. 26) dice que la muda «se la arranca». Lo dejo como está, porque no podía tocarlo y
  el sentido general vale. El hecho exacto es que la uña queda **partida a ras de la carne**.
- El 22 dice que los 400 mineros del señuelo tenían «orden de no terminar». El 26 da el paso por abierto la
  crecida pasada. No lo considero un choque (pudieron terminarlo después), pero lo apunto.
- Comprobado: en la prosa de los dos capítulos no hay palabras prohibidas.
