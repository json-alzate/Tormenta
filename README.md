# TORMENTA

Saga de novelas. Trescientos años de paz susurrada por las comadres se acaban en una noche de
ruido, y cuatro poderosos con alma de ajedrecistas se coronan y se hacen la guerra. Terrahonda
está dentro de una niebla, entre los Aleros (arriba) y los Pensantes (abajo), y no lo sabe. Las
comadres, mudas, acabarán firmando una deuda que el siglo XX terminará de cobrar.

---

## Cómo está organizado este proyecto

Estructura de proyecto Angular aplicada a una novela. El detalle de qué va dónde y por
qué está en [docs/arquitectura.md](docs/arquitectura.md).

```
Tormenta/
├── README.md · METODO.md      ← el mapa y el orden de trabajo
│
├── src/                       ══ LA OBRA ══
│   ├── core/                  invariantes. Si esto cambia, se reescribe la novela
│   │   ├── premisa.md              premisa, promesa al lector, dosificación
│   │   ├── reglas-y-costes.md      qué puede la magia y qué cuesta
│   │   ├── voces-y-pov.md          quién narra y en qué persona
│   │   ├── estilo.md               la mezcla Martin + García Márquez + King
│   │   └── linea-roja-siglo-xx.md  cómo se toca la historia real (delicado)
│   │
│   ├── shared/                la biblia: se consulta a diario, crece cada semana
│   │   ├── personajes/             fichas, una por personaje
│   │   ├── geografia/              Terrahonda y sus reinos
│   │   ├── mundos/                 la Cornisa y la Niebla, los otros dos pisos
│   │   ├── magia/                  las brujas, el Silencio, el Pacto
│   │   ├── cronologia.md           línea de tiempo maestra
│   │   └── glosario.md             términos y ortografía canónica
│   │
│   ├── models/                la forma que debe tener cada cosa (las plantillas)
│   │   ├── capitulo.md
│   │   └── personaje.md
│   │
│   └── libros/                un módulo por libro
│       └── libro-01-nubes-negras/
│           ├── sinopsis.md         qué hace este libro
│           ├── escaleta.md         ← las rutas: orden y qué POV se monta
│           └── capitulos/          los capítulos, uno por archivo
│
├── docs/                      ══ EL PROCESO ══
│   ├── arquitectura.md             dónde va cada cosa y por qué
│   ├── flujo-de-trabajo.md         ramas, PRs, los tres ambientes
│   ├── estados-y-canon.md          qué es canon y cómo se asciende
│   ├── anatomia-de-una-sesion.md   cómo trabajamos los dos
│   ├── recursos.md                 biblioteca y bitácora de lectura
│   └── decisiones-abiertas.md      ⚠️ el backlog: lo que AÚN NO está decidido
│
├── sesiones/                  talleres con ejercicios para ir decidiendo
│   └── NN-tema/                    guia.md (yo) · taller.md (tú) · cierre.md (los dos)
├── tools/                     scripts: lint de canon, conteo de palabras
├── assets/                    mapas, genealogías, referencias visuales
└── notas/                     ideas sueltas, descartes, investigación
```

## Reglas de trabajo

1. **La biblia manda.** Si al escribir una escena aparece un dato nuevo del mundo
   (un nombre, una costumbre, una regla mágica), se anota en la biblia el mismo día.
   Un mundo que se contradice se cae, y el género no perdona.
2. **Nada se borra, todo se muda.** Las ideas descartadas van a `notas/descartes.md`.
   La mitad de lo descartado vuelve tres libros después.
3. **`docs/decisiones-abiertas.md` es el corazón del proyecto ahora mismo.** Es la lista
   de preguntas que todavía no tienen respuesta. Se responde de a poco; cada respuesta
   se mueve a su archivo definitivo en la biblia.
4. **Un capítulo = un POV = un archivo.** Nunca dos cabezas en el mismo capítulo.
5. **La fantasía entra con cuentagotas.** Ver `src/core/premisa.md`, sección "dosificación".

## Estado actual

- Fase: **construcción de mundo**. No se escribe manuscrito definitivo todavía.
- Libro 1 (*Nubes Negras*): esqueleto en `src/libros/libro-01-nubes-negras/`.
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
