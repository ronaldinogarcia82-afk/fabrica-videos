# Modelo: "¿Qué pasa si…?" (experimento con respuesta al final)
**Nichos:** curiosidades (principal), deporte ("¿qué pasa si dejas de dormir 3 días?" — sin promesas médicas), dinero ("¿qué pasa si…?" con datos oficiales)
**Estado:** probando · **Puntuación:** 8/10 · **Creado:** 2026-12-17
**Música sugerida:** cinematico o misterio · **Sonidos:** suave o cine

## Por qué funciona
- Dato del analista (`estadisticas/2026-12-17_curiosidades.md`, patrón 1): "Qué pasa si viertes cemento dentro de un
  hormiguero" hizo ~7,5 M vistas, ~77x la mediana de su canal (vidIQ vía buscador, no verificado).
- La pregunta abre un bucle en el segundo 0 y la respuesta se guarda para el final → retención hasta el último bloque.
- Se copia solo la estructura (pregunta → pasos → resultado); el tema y los dibujos son nuestros.

## Gancho de 3 s (pregunta en voz + `titulo`, imagen del "antes")
- "¿Qué pasa si un rayo cae sobre la arena de una playa?"
- "¿Qué pasa si dejas un huevo crudo dos días dentro de vinagre?"

## Estructura escena por escena (20–22 escenas, 180–195 palabras, 70–95 s)
| Bloque | Voz | Elementos del motor (todo con y ≥ 36) |
|---|---|---|
| Gancho 0–3 s | "¿Qué pasa si ___?" | `emoji` del objeto (y 55) + `titulo` "¿QUÉ PASA?" (y 38), `impacto` |
| Apuesta | "Casi todos creen que ___. Quédate hasta el final." | `encuesta` A/B sin revelar (y 50) |
| Contexto | 2 escenas con el dato base ("un rayo está a 30 000 grados") | `sello` con el número + `emoji` |
| Pasos 1–3 | un corte cada 3–5 s: qué pasa en el primer segundo, después, al final | `contador` / `barra` / `emoji` que cambia |
| Falso final | "Y cuando crees que ya terminó… pasa algo más." | ⏳ + `subida` |
| Revelación | el resultado visual, con nombre propio | `titulo` grande (y 40) + `emoji` (y 60), `impacto` |
| Remate reenviable | una frase que se pueda mandar a alguien ("literalmente vidrio hecho por un rayo") | `sello` |
| Interacción | "¿Qué crees que pasa si ___? Comenta tu idea." | `comenta` |

## Interacción y CTA
- Palabra a comentar: la opción de la apuesta (A/B) o "OTRO" para pedir el siguiente "¿qué pasa si…?".
- CTA: `{"texto": "Comenta A o B", "sub": "¿acertaste?"}`. Serie numerada "¿Qué pasa si…? #N" con el mismo cierre.

## Reglas
- Dato verificable (fuente en `textos.md`): nada de experimentos peligrosos para imitar en casa; no repetir animales de los últimos 14 días (pulpo).

## Historial
- 2026-12-17: creado a partir del patrón 1 de curiosidades.
- 2026-12-20: variante dinero "contador que BAJA" (aguinaldo lunes→domingo con `contador` descendente y `sello` de precio por día; giro: cobro de enero, montos marcados "ejemplo"). Patrón 1 de `estadisticas/2026-12-20_dinero.md`.
