# Anatomía de una sesión

Una sesión es un bloque de trabajo con **una sola pregunta que responder** y ejercicios
concretos para responderla. El reparto es fijo:

> **Tú descubres. Yo pregunto, presiono y pulo.**
>
> Yo no decido el contenido de tu novela. Cuando te dé ejemplos, son para que reacciones
> —para que veas la forma de la respuesta— no para que los adoptes. Si adoptas mis
> ejemplos tal cual, la novela se vuelve mía y deja de interesarte a los tres meses.

## Estructura de una sesión

```
sesiones/NN-tema/
├── guia.md      ← lo escribo yo: la pregunta, los ejercicios, los recursos. NO se toca
├── taller.md    ← lo escribes tú: las respuestas en crudo. Nadie más lo juzga
└── cierre.md    ← lo llenamos los dos al final: qué quedó, qué se descartó, qué falta
```

## Las cinco fases

**1. Apertura.** Abres la rama `sesion/NN-tema` y lees `guia.md` entero antes de escribir
nada. Los ejercicios están en orden a propósito: los primeros son indirectos y sirven para
que el último salga solo.

**2. Taller (solo tú).** Rellenas `taller.md`. Sin mí. Reglas:
- **Escribe mal.** Es cocina. La calidad de la frase no importa, importa que sea verdad.
- **No te saltes los ejercicios que te parezcan tontos.** Suelen ser los que funcionan,
  porque son los que no puedes contestar con la respuesta que ya tenías preparada.
- **No borres tu primera respuesta** aunque la cambies. La primera suele ser el cliché, y
  el cliché es información: te dice de qué hay que huir.
- Si un ejercicio no te sale, escribe *"no me sale"* y sigue. Eso también es un dato.

**3. Reposo.** Una noche, mínimo. Lo dice también el flujo de trabajo y es en serio.

**4. Discusión (los dos).** Haces push, abres el PR y me lo dices. Yo leo el taller y
trabajo así:
- Te señalo dónde hay **cliché** y dónde hay algo **tuyo** —la diferencia se nota, y casi
  siempre está en los detalles raros que escribiste sin pensar.
- Te aplico los **tests** de la guía sin piedad. Si un deseo no pasa el test, no pasa.
- Te digo qué **consecuencias** tiene lo que decidiste: a qué obliga en el libro 3, qué
  personaje se vuelve necesario, qué otra decisión acabas de tomar sin darte cuenta.
- Te propongo **variantes** de lo que tú escribiste (no ideas mías nuevas): la misma idea
  llevada más lejos, o al revés, o quitándole lo obvio.
- Si algo está bien, te lo digo y seguimos. No todo tiene que dar vueltas.

**5. Cierre.** Llenamos `cierre.md`, trasladas lo aprobado a `src/`, tachas lo
respondido en `docs/decisiones-abiertas.md`, y mergeas. Recién ahí es canon.

## Duración y expectativa

| | |
|---|---|
| Taller | 60–120 min. Si te lleva menos de 45, probablemente contestaste con lo que ya sabías |
| Reposo | una noche |
| Discusión | 30–60 min conmigo, y puede dar dos o tres vueltas |
| Cierre | 20 min. No lo saltes: es lo que convierte el trabajo en algo que existe |

**Una sesión por semana es un ritmo excelente.** Dos, si tienes energía. La velocidad no
es el objetivo: en este proyecto lo caro no es escribir, es decidir mal y darse cuenta
tres libros después.

## Qué hago yo si te bloqueas

Dímelo y cambio de herramienta, en este orden:

1. **Preguntas más pequeñas.** Casi siempre el bloqueo es que la pregunta es muy grande.
2. **Menú de opciones** para que descartes. Es mucho más fácil saber qué está mal que qué
   está bien, y descartar también es decidir.
3. **Escribir la escena en vez de la definición.** Si no sabes qué quiere un personaje,
   escribe tres párrafos en los que discute con alguien. Ahí sale.
4. **Dejarlo abierto y seguir.** No todo tiene que decidirse ahora. Lo que se puede
   posponer, se pospone —y se anota en `docs/decisiones-abiertas.md`.

## Cómo pedirme cosas entre sesiones

- «Léeme el taller de la sesión N» → hago la fase 4.
- «Dame más ejercicios sobre X» → añado a la guía.
- «Prepara la sesión N+1» → creo la carpeta y la guía.
- «¿Con qué choca esto?» → reviso la biblia y te digo qué contradice o qué obliga.
