# TORMENTA

Saga de novelas. Cuatro reyes con alma de ajedrecistas se hacen la guerra en un mundo
que, sin que ellos lo sepan, es solo la planta baja de otro. Arriba viven los Aleros.
Abajo de la niebla, los Pensantes. Y en los márgenes, las brujas mudas siguen pagando
una deuda que empezó hace siglos y que el siglo XX terminó de cobrar.

---

## Cómo está organizado este proyecto

```
Tormenta/
├── README.md                  ← este archivo (mapa + reglas de trabajo)
├── METODO.md                  ← cómo se aborda la saga y en qué orden. Leer antes de empezar
├── biblia/                    ← la "verdad" del mundo. Se consulta antes de escribir.
│   ├── 00-premisa.md              premisa, promesa al lector, tono
│   ├── 01-los-cuatro-reyes.md     los reyes y su ADN ajedrecístico
│   ├── 02-terrahonda.md           geografía, política, casas, economía
│   ├── 03-los-aleros.md           criaturas de las alturas (gárgolas/tortugas)
│   ├── 04-la-niebla-y-los-pensantes.md   el combate mental
│   ├── 05-las-brujas-y-el-silencio.md    magia de la voz, el Arrendajo
│   ├── 06-la-deuda-y-el-siglo-xx.md      el pacto y la historia real (delicado)
│   ├── 07-la-escuela-del-agua.md         filosofía Bruce Lee de los protagonistas
│   ├── 08-reglas-y-costes.md      qué se puede y qué cuesta (magia dura)
│   ├── 09-voces-y-pov.md          quién narra, cómo, y por qué
│   ├── 10-estilo.md               la mezcla Martin + García Márquez + King
│   ├── 11-glosario.md             términos, nombres propios, ortografía canónica
│   ├── 12-cronologia.md           línea de tiempo maestra
│   └── 13-decisiones-abiertas.md  ⚠️ lo que AÚN NO está decidido
├── docs/                      ← el proceso: flujo de trabajo, estados, sesiones, recursos
├── sesiones/                  ← talleres con ejercicios para ir decidiendo la historia
│   └── NN-tema/                   guia.md (yo) · taller.md (tú) · cierre.md (los dos)
├── libros/                    ← un directorio por libro
│   └── libro-01-nubes-negras/
│       ├── sinopsis.md
│       ├── escaleta.md             lista de capítulos con POV
│       └── capitulos/              los capítulos, uno por archivo
├── personajes/                ← una ficha por personaje
├── plantillas/                ← moldes para capítulo y personaje
└── notas/                     ← ideas sueltas, descartes, investigación
```

## Reglas de trabajo

1. **La biblia manda.** Si al escribir una escena aparece un dato nuevo del mundo
   (un nombre, una costumbre, una regla mágica), se anota en la biblia el mismo día.
   Un mundo que se contradice se cae, y el género no perdona.
2. **Nada se borra, todo se muda.** Las ideas descartadas van a `notas/descartes.md`.
   La mitad de lo descartado vuelve tres libros después.
3. **`13-decisiones-abiertas.md` es el corazón del proyecto ahora mismo.** Es la lista
   de preguntas que todavía no tienen respuesta. Se responde de a poco; cada respuesta
   se mueve a su archivo definitivo en la biblia.
4. **Un capítulo = un POV = un archivo.** Nunca dos cabezas en el mismo capítulo.
5. **La fantasía entra con cuentagotas.** Ver `00-premisa.md`, sección "dosificación".

## Estado actual

- Fase: **construcción de mundo**. No se escribe manuscrito definitivo todavía.
- Libro 1 (*Nubes Negras*): esqueleto en `libros/libro-01-nubes-negras/`.
- **Siguiente paso: el bloque A.3** — el deseo de cada rey, una frase cada uno. Sin eso
  no hay guerra, hay ruido. El orden completo de trabajo está en `METODO.md`.

## Títulos de la saga (candidatos)

La saga se llama **Tormenta**. Cada libro toma un estadio de la tormenta:

| # | Título candidato | Estadio | Sensación |
|---|---|---|---|
| 1 | **Nubes Negras** | la carga eléctrica antes de nada | amenaza, calma falsa |
| 2 | **Relámpago Seco** | luz sin lluvia, violencia sin alivio | la guerra abierta |
| 3 | **La Crecida** | el agua sube, se pierde el suelo | lo sobrenatural desborda |
| 4 | **El Ojo** | el centro quieto de la tormenta | revelación, tregua envenenada |
| 5 | **Cola de Nube** | el embudo que toca tierra | catástrofe |
| 6 | **Después del Agua** | lo que queda | consecuencia |

Otros en reserva: *Granizo*, *Marea Alta*, *Viento Sur*, *Rompiente*, *Ceniza Mojada*,
*Los Truenos de Marzo*, *La Última Gota*.
