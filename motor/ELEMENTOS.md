# Catálogo del motor de animación (`guion.json`)

```json
{
  "nicho": "deporte",                 // carpeta y estilo de config.json → nichos
  "slug": "cansa-mas",                // nombre del archivo final
  "musica": "motivacional",           // motivacional | epico | misterio | alegre | triste | tension
  "voz_estilo": "(opcional) cómo debe leer la voz",
  "max_palabras": 6,                  // (opcional) palabras por bloque de subtítulo
  "subs_y": 17,                       // (opcional) altura de subtítulos en % de pantalla
  "escenas": [
    {
      "voz": "¿Qué crees que cansa más?",   // lo que dice la voz (= subtítulo). Una frase por escena.
      "resaltar": ["cansa"],                // palabras con caja de color
      "fondo1": "#3a1d0a",                  // (opcional) cambia el color de fondo en esta escena
      "particulas": "nieve",                // (opcional) nieve | monedas | bokeh | chispas | ninguna
      "camara": "in",                       // (opcional) in | out (zoom lento)
      "elementos": [ { "tipo": "emoji", "e": "🤔" } ]
    }
  ],
  "cta": {"texto": "Comenta HOY", "sub": "si empiezas hoy", "segundos": 2.5}
}
```
(Los comentarios `//` son solo explicación: en el archivo real no van.)

## Por escena (además de voz/resaltar/elementos)
- `"subida": true` → sonido de tensión que sube ANTES de esta escena (para revelaciones).
- `"impacto": true` → golpe grave al empezar la escena.
- Los efectos (whoosh en cortes, pop, golpe, ding en "comenta"/encuesta, tick en contadores) se ponen solos.
  Por elemento: `"sfx": "no"` para quitarlo o `"sfx": "golpe"` para forzar uno.

## Propiedades comunes de todo elemento
- Posición: `"pos": "arriba" | "centro" | "abajo"` o `"y": 0-100` (% de alto) y `"x": 0-100` (% de ancho).
- `"en": 0.5` segundos después de que empieza la escena para aparecer.
- `"dur_entrada": 1.8` segundos que dura la animación de entrada (por defecto 0.5). Con `anim: "pop"` y un valor alto (1.5–2) el título se acerca despacio (gancho "ACERCA"); deja la escena al menos 0.5 s más larga que `dur_entrada` y usa `tam` ≤ 220 para que no se corte de ancho.
- `"anim"`: `pop` | `golpe` | `subir` | `bajar` | `caer` | `izq` | `der`.
- `"latir": true` (pulsa), `"flotar": false` (quita flotación en emojis), `"rot": -8` (grados).

## Tipos
| tipo | campos | uso típico |
|---|---|---|
| `emoji` | `e`, `tam` (px, 300–600) | dibujo principal de la escena (🏋️ 💸 🐙 ⏰ 📦 🔥) |
| `titulo` | `texto`, `tam` (100–240), `color` | palabra gigante: "HOY", "LUNES", "AZUL" |
| `sello` | `texto`, `sub`, `color` | sello de precio o dato: "$4 / CADA DÍA", "10 / KILÓMETROS". El tamaño de letra se ajusta solo al largo (`sub` largo pasa a 2 líneas); mejor `texto` ≤ 6 caracteres y `sub` ≤ 20 |
| `contador` | `desde`, `hasta`, `prefijo`, `sufijo`, `etiqueta`, `dur`, `lineal` (true = avanza a ritmo constante, para cuentas regresivas tipo "tienes 5 segundos"; dale `dur` 5 y deja la escena ≥ `en`+`dur` con `pausa_antes` en la escena siguiente) | números que suben: "$1,460 EN UN AÑO". La letra se achica sola si el valor final con prefijo/sufijo pasa de ~7 caracteres ("+36 MILLONES" cabe) |
| `celular` | `titulo`, `icono`, `mensajes:[{de:"yo"/"otro", texto}]`, `cada` | chat, banco, grupo: mensajes que van apareciendo |
| `notif` | `icono`, `titulo`, `texto` | notificación del teléfono: alarma, banco, app |
| `lista` | `items:[...]`, `cada`, `numeros` (opcional, p. ej. `[3,2,1]`) | pasos o tips que aparecen uno a uno |
| `comparar` | `izq:{titulo,emoji,texto}`, `der:{...}`, `retraso` | antes / después, mal / bien |
| `atleta` | `etiqueta` (nombre debajo); `pose`: parado, levantar (con `kg`), encadenado, sentado, fuerte, pensando, colgado (colgado de una barra con los brazos arriba y los pies en el aire, leve vaivén; más con `sudor`), equilibrio (en un pie, brazos abiertos; tambalea más con `sudor`); marcha (marcha en el lugar: rodillas arriba alternadas y brazos balanceándose, animada); cuerda (saltar la cuerda de frente: la cuerda naranja da una vuelta cada ~0.55 s pasando por encima de la cabeza y bajo los pies, y el cuerpo salta bajito cuando pasa abajo; `vel` cambia el ritmo; `error`: alto —salto muy alto, flecha roja de altura y círculo en los pies—, talones —piernas rígidas, círculo rojo y rayas de golpe en los pies al aterrizar—, brazos —gira con los brazos abiertos, círculos rojos en los codos— o sin `error` = bien hecha, codos pegados; cara `triste` con error y `decidido` sin error si no se indica `cara`; usa `y` ≈ 66 con `tam` 0.75); correr (trotar de frente: rodilla arriba y talón atrás alternados, brazos a 90° opuestos, rebote del cuerpo y líneas de velocidad a los lados; `vel` 0.6 = lento/cansado, 1 normal, 1.4 rápido; cara `decidido` si no se indica `cara`); plancha (vista lateral en plancha de antebrazos, ancho ~1000 px con `tam` 1; `error`: cadera_baja, cadera_alta, cuello —círculo rojo en la falla— o sin `error` = bien hecha con línea verde cabeza-talones; `guia: false` quita la línea; usa `musculo`, ignora `cara`); puente (puente de glúteo, vista lateral boca arriba: la cadera sube hasta la línea verde hombro-rodilla, aprieta arriba —aro de color en el glúteo— y baja lento, una repetición cada ~3.3 s; ancho ~1000 px con `tam` 1, usa `y` ≈ 50; `vel` cambia el ritmo; `guia: false` quita la línea; usa `musculo`, ignora `cara`); flexion (vista lateral haciendo flexiones que suben y bajan, ancho ~1000 px con `tam` 1; `variante`: inclinada —manos en un banco—, rodillas, normal —puntas de los pies, por defecto—; `error`: cadera_alta —cola arriba, círculo rojo en la cadera— o sin `error` = bien hecha con línea verde; `guia: false` quita la línea; `vel` cambia el ritmo; usa `musculo`, ignora `cara`); zancada (vista lateral mirando a la derecha, baja y sube recto una vez cada ~2.6 s, ancho ~1000 px y alto ~800 px con `tam` 1 —usa `tam` ≤ 1.05 para que el piso no se salga—; `error`: rodilla_adentro —círculo rojo en la rodilla de adelante y flecha hacia adentro—, paso_corto —pie de adelante cerca y talón levantado, círculo rojo en el talón—, torso —torso inclinado al frente, círculo rojo en el torso— o sin `error` = bien hecha con línea verde vertical y flechas arriba/abajo; `guia: false` quita la línea; `vel` cambia el ritmo; usa `musculo`, ignora `cara`); sentadilla (de frente: baja lento, pausa abajo y sube, una repetición cada ~3.2 s; con `kg` lleva la barra sobre los hombros con el peso escrito arriba, sin `kg` brazos al frente; `respira: true` muestra arriba la etiqueta INHALA ⬇ al bajar y EXHALA ⬆ al subir; `vel` cambia el ritmo; cara `decidido` si no se indica; usa `y` ≈ 60 con `tam` 0.75); `musculo` (0.6 flaco – 1.25 fuerte); `cara`: feliz, triste, decidido, arriba; `sudor`: true; `tam`; `logo` | personaje dibujado del nicho deporte (como el video de referencia) |
| `maquina` | `modelo`: hack, prensa (vista de lado, haciendo repeticiones); `etiqueta`; `vel`; `musculo`; `sudor`; `tam` | máquinas de gimnasio animadas |
| `marcador` | `a`, `b` (nombres), `pa`, `pb` (puntos), `sa`, `sb` (texto chico), `gana`: "a" o "b" | marcador de duelo "X VS Y" por rondas |
| `nube` | `texto`, `arriba` (por defecto "IMAGINA") | nube de pensamiento para "Imagina…" |
| `comenta` | `palabra`, `texto` ("Comenta"), `arriba`, `icono` | recuadro de comentario: "Comenta FUERZA" |
| `encuesta` | `pregunta`, `a`, `b`, `pa`, `pb` (%), `revelar` (seg) | encuesta tipo historia: "¿Pierna o brazo?" con barras que se llenan |
| `barra` | `etiqueta`, `desde`, `valor` (0–100), `dur`, `derecha` (texto que reemplaza el % de la derecha, p. ej. "≈ 2 KM" o "¿?"; úsalo cuando el % no sea un dato real) | progreso que sube o baja |

Reglas de diseño: máximo 2 elementos por escena; el dibujo principal en el centro (y 45–60);
deja libre el 10–25 % de arriba para los subtítulos. Si una idea necesita un tipo nuevo, el agente
**animador** lo agrega a `motor/plantilla.html` y a esta tabla.


## Sonido de cada video (en la raíz del guion.json)
| Campo | Valores |
|---|---|
| `musica` | motivacional, epico, misterio, alegre, triste, tension, lofi, trap, cinematico, retro, latino (la semilla del slug cambia tono y acordes) |
| `sonidos` | paquete de efectos: clasico, 8bit, suave, cine, caricatura (si falta, se elige por el slug) |
| `voz_edge` | otra voz gratis: hombre Jorge, Alonso, Gonzalo, Sebastian, Alex; mujer Dalia, Salome, Paloma, Paola, Camila (`config.json` → `voz.edge.voces_para_variar`) |
