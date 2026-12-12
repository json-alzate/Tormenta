# Informe 01 — Auditoría de canon (diseño nuevo vs. biblia de agosto)

Fecha: 2026-10-21. Rutas relativas a `src/` salvo las marcadas `raíz`. Prioridad: **A** rompe el diseño nuevo, **B** desactualizado, **C** cosmético.

## 1. Contradicciones con la biblia vieja

| Archivo:línea | Hoy dice | Choque | Edición propuesta |
|---|---|---|---|
| core/premisa.md:15 (A) | «se disputan un trono vacío desde hace veinte años» | no hay trono ni 20 años | «viven el final de trescientos años de paz susurrada por las comadres; una noche de ruido los deja sin consejo y cada uno acaba coronándose» |
| premisa.md:25-30 (A) | brujas perdieron la voz «hace siglos» y firmaron con el Arrendajo | el Silencio abre el libro 1; el Pacto cierra la saga | «En el libro 1 las comadres pierden la voz; en el 6 la recuperan con un pacto cuya cosecha cobrará el siglo XX» |
| premisa.md:39-40 (A) | pregunta del agua: «sin forma, sin estilo, sin trono» | descartada | «¿Quién habla cuando hablas? Algo ajeno puede vivir en ti y sentirse tuyo» |
| premisa.md:49-51 (A) | L1 brujas: «una vieja muda»; L2: «primer POV de bruja» | Eulalia es POV en 8 capítulos del L1; las mudas son un efecto, no un paisaje | L1: «comadres que gobiernan en secreto; la Noche; mudas en mercados (1.ª persona desde el principio)»; borrar «primer POV» del L2 |
| core/reglas-y-costes.md:20 (A) | magia de bruja: clima, curación, fuego, cerraduras; «hay que decirlo en voz alta» | poder = palabra susurrada; la Noche las vence por ruido | «Palabra de comadre: persuade a un oído (la cola); clima por canto en coro. Límite: se pierde bajo ruido ajeno» |
| reglas-y-costes.md:43-45 (A) | reloj: Niebla sube / deuda crece / trono vacío 20 años | las tres cuentas dejan de existir | «1. Las comadres sin voz hasta el Pacto. 2. La Tapa y la niebla, hasta que los Aleros la rompan (L4). 3. Cuatro coronas y la gran guerra» |
| core/voces-y-pov.md:33-34 (A) | «No puede hablar. Ningún diálogo suyo» | antes de la Noche susurra y dialoga (cap. 2, 6, 9, 12) | «Antes de la Noche susurra; desde el cap. 19 no puede hablar y lo que quiere decir es pensamiento» |
| core/estilo.md:39-46 (B) | muestra: «el mes en que murió el rey», «siempre habían sido ciento cuatro» | no hay rey; las vigas son 104, luego 115 | «…el mes en que murió el Cabecera… eran ciento cuatro, una por muerto» |
| core/la-escuela-del-agua.md (todo) (A) | filosofía Bruce Lee, maestro, discípulo, contrafigura | descartada | mover entero a `notas/descartes.md` (2026-10-21); borrar del árbol |
| core/linea-roja-siglo-xx.md:46-52, 56-60 (B) | revelación L2-L5; «¿mismo mundo?» abierta | L1 trae al Arrendajo y mudas antes; Terrahonda = nuestro pasado, Pacto en L6 | tabla: L6 «el Pacto es el origen de la Deuda»; cerrar pregunta 1: «Terrahonda es nuestro pasado» |
| shared/geografia/terrahonda.md:5, 19-25, 30, 36, 41-44 (A) | «cuatro reinos», «Rey: …», «Casa gobernante: los ¿?» | doce Sillas; son Sentados hasta sus coronas (c.6-7) | «Las doce Sillas (cuatro mayores)… Sentado del Norte (rey desde la crecida 6)… Casa Arce» |
| terrahonda.md:46-51, 59-61 (A) | sección «El trono vacío»; Orden del Trono Vacío «ya no cree en nada» | sustituidos por la Concordia y la Orden de la Mesa Puesta | reemplazar por «Ver `geografia/la-concordia.md`»; «Orden de la Mesa Puesta: pone la mesa; archivo que lee Lázaro» |
| terrahonda.md:33-34 (A) | niebla de los Vados «es niebla normal» | datos-fijos y caps. 3, 21, 32 la hacen «cosa viva» | «la niebla de los Vados parece viva; nadie sabe si es la de abajo» |
| shared/glosario.md:20, 22, 38-39, 43, 50 (A) | Ciudad Alta «trono vacío»; Niebla «sube»; Silencio −300; Pacto; «Orden del Trono Vacío» | todos viejos | «sede de la Mesa»; «frontera entre Aleros y Pensantes; Terrahonda está dentro; no sube»; «Silencio = Noche del Estruendo, crecida 2 del L1»; «Pacto: libro 6»; «Orden de la Mesa Puesta» |
| glosario.md:43 (B) | Chaturanga = partida mental | la tabla viene de los Pensantes y provoca encaramamiento | «Chaturanga: nombre en un libro viejo de la tabla; nadie lo conecta con nada» |
| shared/cronologia.md:15-57 (A) | −320 Silencio, −80 Pacto, −20 último rey, −5 tregua, −3 Otón | nada de eso existe | reescribir: −300 origen de la Concordia ⚠️; c1 muere Eustaquio; c2 Noche; c3 Rueda; c5 Otón desaparece; c6-7 coronas; c8 epílogo; Pacto = fin del L6 |
| shared/magia/las-brujas-y-el-silencio.md:5, 11-15, 17-33 (A) | magia = voz en voz alta, «no si se susurra»; Silencio hace 300 años; mudas «300 años en el paisaje» | choca con la palabra susurrada, la Noche del L1 y la causa humana | borrar bloque; remitir a `la-noche-del-estruendo.md`; «quién lo hizo: la Sordina» |
| las-brujas…:35-68 (A) | Pacto ya firmado; Cobradoras/Rotas/Nuevas «en guerra desde hace generaciones»; «pagaron 300 años» | el Pacto es futuro; las mudas existen desde la crecida 2 | «Pacto (libro 6): …»; las tres corrientes nacen tras la Noche (Nuevas = Tulia) |
| shared/mundos/la-cornisa-y-los-aleros.md:6-7, 25-34, 46-48, 53-54 (A) | TODO autor; «misma geografía de Terrahonda vista desde arriba»; «la niebla sube», guerra contra ella; planean con membranas | desde la Cornisa Terrahonda no existe; la niebla no sube; el autor rechaza membranas | «Los Aleros no saben de Terrahonda»; «la niebla está ahí y nadie sabe por qué»; quitar membranas; ⚠️ nueva amenaza para su guerra |
| shared/mundos/la-niebla-y-los-pensantes.md:1-3, 12, 16-24, 28, 81-90 (A) | «reloj de arena», «habitan la Niebla», sección «Por qué suben» | el autor ya lo corrigió en la nota; Pensantes viven debajo | niebla = frontera con Terrahonda dentro; Pensantes debajo; borrar «Por qué suben»; quitar «no tienen manos» |
| shared/personajes/los-cuatro-reyes.md:16, 32, 47, 62, 73-75, 79-90, 96-102 (B) | «Reino de…», La Mansa «reina que heredó», Otón «Rey sin Trono, heredero legítimo», Morphy «hijo de Candela», Karpov «heredero de Duarte» | Sentados; sin trono; Néstor (hijo de Duarte) es Morphy | «Sentado de…»; «Sentada del Sur; se corona sola (c.7)»; «Rey sin Mesa cuando cae»; Morphy = Néstor Duarte |
| personajes/README.md:14-26, 31-35 (B) | `la-mansa-????`, maestro/discípulo/contrafigura, `la-muda` | Leocadia Arce; escuela descartada; Eulalia | fichas: Leocadia Arce, Eulalia, Zenobia, Néstor, Cornejo, Pólder, Tovar, Lázaro, Casiano; borrar «La escuela del agua» |
| raíz README.md:3-6, 25, 43-44, 76-79 (B) | «planta baja de otro»; «deuda que empezó hace siglos»; escuela-del-agua; «no se escribe manuscrito»; «siguiente paso A.3» | tres mundos de espíritus; Pacto al final; ya hay partes/ y manuscrito | «Terrahonda, dentro de la niebla, entre los Aleros y los Pensantes»; «deuda que se firma al final»; quitar escuela; añadir `partes/`, `_trabajo/` |
| raíz METODO.md:18-21, 55-62 (B) | capa oculta incluye Silencio; ejemplo ✅ «rehenes en la misma corte» | el Silencio es visible y del L1; rehenes descartados (descartes 09-21) | ejemplo: «quiere doce Sentados que se levanten a la primera orden» |
| docs/decisiones-abiertas.md:19-21, 26-35, 44-48, 56-65, 80 (A) | A.2 reina; A.4 «tregua»; A.5 «último rey»; A.6 «mismo maestro»; B.3 «por qué sube»; B.4; C.1; C.3; D.5 | cerradas o mal planteadas | mover a «Respondidas»: A.5 «no hay rey: murió Eustaquio»; A.6 «no se criaron juntos»; B.3 «no sube»; B.4 «no»; C.1 «la Sordina»; C.3 «nuestro pasado»; D.5 «Néstor» |
| sesiones/01-los-deseos/guia.md:60-65, 88 (B) | «crecieron juntos, mismo maestro»; remite a la-escuela-del-agua | contradice el diseño | «Asume que no se criaron juntos: se conocen por cartas y por el estilo»; quitar remisión |
| sesiones/01…/taller.md:52-61, 69-131 (B) | Ejercicios 1-7 vacíos | los deseos ya están cerrados en datos-fijos | marcar «superado por datos-fijos 2026-10-21» o volcar deseos |
| notas/ideas.md:2, 11-12, 22-25, 31 (B) | carnaval «cuarenta años»; «Orden del Trono Vacío»; cuadra degradada de los Aleros; «murió el rey» | la tabla viene de los Pensantes; el carnaval nace en la Noche | tachar o reescribir; añadir TODO del autor ya resuelto |
| notas/descartes.md (B) | falta lo nuevo | | añadir: trono/tregua 20 años, escuela del agua, maestro común, Silencio hace 300 años, Pacto −80, niebla que sube |
| docs/arquitectura.md:80, assets/README.md:9, sesiones/README.md:19 (C) | «Orden del Trono Vacío»; «cuatro casas… trono vacío»; «rompe la tregua» | términos viejos | «Orden de la Mesa Puesta»; «casas de los Sentados y las comadres»; «¿Qué rompe la paz?» |

## 2. Incoherencias internas del diseño nuevo

1. **Zenobia muere y no muere.** `la-noche-del-estruendo.md:76` («7.ª vela: la muerte de Zenobia») contra `datos-fijos:82` («No muere») y los caps. 19 y 25. Corregir la tabla de velas.
2. **Estaciones.** Si una crecida es agua+seca (datos:9) y Eustaquio muere al final del agua de c1, el orden es agua→seca. El cap. 10 «crecida 2, la seca» queda después de la Noche (fin del agua de c2). Además los caps. 8-9 «c2, el agua» chocan con que la Mansa fije la fecha para «las lluvias del año que viene». Propuesta: caps. 8-9 = final de la seca de c1; caps. 10-14 = c2, el agua.
3. **El silencio llega a destiempo.** `noche:76`: silencio «de golpe» en la 7.ª vela; cap. 16: las voces se van una a una entre la 3.ª y la 5.ª.
4. **Comadres que gritan.** `noche:13` («solo hablan bajito y de a uno») contra 200 comadres cantando en coro (cap. 16) y `datos:112` («magia… dicha en voz alta»). Falta explicar por qué no gritan más fuerte, y por qué llaman una tormenta si Zenobia juzga la Vela «inofensiva» (cap. 9).
5. **Quién sabe qué.** Cap. 9: Zenobia «lo sabe» y aprueba; cap. 16: «¿Tú lo sabías?». Cap. 2 ordena «hacerlo loco» sin ver el plan. Definir qué sabe Zenobia y cuándo.
6. **Orden del descubrimiento.** Sinopsis: Otón «descubre» la cola en la parte I. Pero en el cap. 1 Duarte escribe «Cera, no vino», en el cap. 2 Otón ya usa cera y dice «Ya no me lo digas bajito», y en el cap. 15 sabe desde hace un año que ella es comadre. Duarte (cap. 3) sospecha hace dos años y aun así en el cap. 18 oye su pensamiento «sin cola por primera vez en cuarenta años», tras un año de cera.
7. **Candela.** El médico le da «dos crecidas» (cap. 14, c2; datos:49) y en c6 se corona y es POV (cap. 29).
8. **Edades fijas en c1 usadas hasta c8.** Mansa «31» en el cap. 8; «18 años menor» en el cap. 21 (c3). Néstor tiene 17 en c1 y «19 en cap. 10» (c2), y «lleva dos años» fuera: o el cap. 10 pasa a c3 o Néstor tiene 18 en c1. **Riesgo:** la escena sexual exige 19+ (datos:88).
9. **Judit.** Cap. 24 (c5): llega a Los Vados como refugiada; cap. 27 (c5): la destituyen y «parte hacia el sur»; datos:99: «pasa al Sordo en el cap. 27». Además el cap. 25 (c4) va después del 24 (c5).
10. **Cañada.** Datos:15 «Duarte inunda Cañada», pero el cap. 24 dice «su propia llanura» y es la Silla de Cañada la que invade.
11. **«Doce hombres».** `datos:34` y el cap. 20, pero cuatro Sentados son mujeres (Mondragón, Brezo, Escalona, Arce).
12. **Cabecera hereditario o electo.** Otón «no heredó el sillón» (datos:70, cap. 1); la Concordia dice que no hay trono ni dinastía y la Mesa elige a Ocampo en once minutos. La Concordia llama «Mariscal», «Maestre» y «Almirante» a los cuatro cuando los tabla como Sentados.
13. **«La única vez que los cuatro se sientan juntos sin que nadie dicte» (`noche:43`).** Se sientan juntos en el velorio (cap. 1), en la Mesa (cap. 13) y de nuevo sin cola en el cap. 20.
14. **Tabla.** Eustaquio la prohíbe («No la juegues») y ya sabía de la cola («nada mío en veinte años»): ¿de dónde la sacó y quién lo calló? Casiano muestra uñas rotas sin tocar la tabla. ¿Qué hace la tabla: partida (Pensantes) o encaramamiento (Aleros)?
15. **Circularidad.** Las comadres tienen la palabra 300 años antes de que el Pacto (L6) se firme; la hilo dice «romper la niebla no destruye Terrahonda» (:41) y luego pactan para «reconstruir la niebla» (:52).
16. **Nombres.** Anselmo ×3 (Tovar, padre de Candela, «Ancelmo» Rueda); Casilda ×2 (Brezo, madre de la Mansa) más Casiano/Casimira; Quirós/Quiroga; Ismael Tarazona (relato 1). «Mesa Puesta» = Orden + salón + archivo; «Vela» = Noche, ritual y hora.
17. **Archivos citados que no existen:** `las-ocho-sillas.md`, `guerras-de-la-sucesion.md` (`concordia:48, 67`).
18. **Regla de POV rota.** Escaleta:71 prohíbe más de 4 capítulos de ausencia; la incumplen Néstor (12), Candela (11), Vantre (10), Duarte (9 y 8) y Otón (7).
19. Cap. 22 «campaña de invierno» y Reyes:23 «ataca en invierno»: no hay inviernos. Cap. 18 «el Sordo literalmente sordo» contra Reyes:43 («oye perfectamente»). Cap. 34: «doce platos» frente a «doce más el Cabecera». Cap. 25 siembra «nombre de Otón» (es el de Eulalia). `datos:73-74` tiene una frase rota.

## 3. Checklist de archivos

- [ ] **Reescribir `core/premisa.md`**: frase y párrafo con la Concordia, la Noche y el Pacto al final; pregunta «¿quién habla cuando hablas?»; tabla de dosificación nueva.
- [ ] **Reescribir `core/reglas-y-costes.md`**: poderes (palabra susurrada, tabla, Noche), reloj nuevo, Arrendajo solo en L6.
- [ ] **Corregir `voces-y-pov.md`, `estilo.md`, `linea-roja-siglo-xx.md`**: según la tabla de arriba.
- [ ] **Retirar `la-escuela-del-agua.md`** a descartes.
- [ ] **Promover a `canon` tras revisión**: `hilo-conductor.md`, `la-concordia.md`, `la-noche-del-estruendo.md`.
- [ ] **Reescribir `terrahonda.md`, `glosario.md`, `cronologia.md`, `las-brujas-y-el-silencio.md`**, y **recortar `cornisa` y `niebla`** al modelo de tres mundos.
- [ ] **Crear `geografia/las-ocho-sillas.md`**: los ocho Sentados menores y sus tierras (o quitar la remisión).
- [ ] **Crear `geografia/ciudad-alta.md`** y **`facciones/orden-de-la-mesa-puesta.md`**: palacio, archivo, gárgolas, rito de los platos.
- [ ] **Crear `magia/la-cola-y-el-consejo.md`**: mecánica del susurro, la cera, los sordos, qué sabe cada uno.
- [ ] **Crear `objetos/la-tabla.md`**: sesenta y cuatro casillas, procedencia, efectos, qué sabía Eustaquio. Sin nombrarla ajedrez.
- [ ] **Crear fichas**: Otón, Eulalia, Zenobia, Vantre, Duarte, Candela, Leocadia, Néstor, Cornejo, Pólder, Tovar, Lázaro, Casiano, Ocampo, Rueda, Tulia, Ignacia. Añadir árboles genealógicos y mapas.
- [ ] **`datos-fijos.md`**: añadir el orden agua→seca, la solución de edades y los puntos 8, 9, 10 y 11.
- [ ] **Actualizar `README`, `METODO`, `decisiones-abiertas`, `sesiones/01`, `notas/*`, `docs/arquitectura`, `assets/README`, `sesiones/README`** con los reemplazos de la tabla.

## 4. Preguntas para el autor (por importancia)

1. ¿Cuántos años abarca la saga? Zenobia (79) es la arquitecta del Pacto del L6 y Candela se muere ya.
2. ¿De dónde viene la palabra de las comadres si el Pacto es al final? ¿Es un bucle deliberado? ¿Quién fundó la Concordia hace 300 años?
3. ¿Qué hace la tabla: partida mental, llave del encaramamiento, o las dos? ¿Qué sabía Eustaquio y cómo murió?
4. ¿Quién sabía del consejo antes de Otón (Eustaquio, la Mansa, Rueda…)? ¿Es secreto de los Sentados o de todos?
5. ¿Por qué llaman las comadres la tormenta? ¿Para taparlos o para atacar? ¿Qué sabía Zenobia?
6. ¿El Cabecera se hereda o se elige? ¿Por qué Otón «debía» sentarse?
7. ¿Cuánto vive Candela? ¿Se equivoca el médico?
8. ¿Qué amenaza justifica la guerra y la cultura de los Aleros si la niebla no sube?
