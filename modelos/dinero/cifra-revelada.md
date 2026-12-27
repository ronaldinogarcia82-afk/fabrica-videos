# Modelo: Cifra revelada al final (misterio → conteo → número)
**Nichos:** dinero (principal), curiosidades ("¿cuánta agua bebes en toda tu vida?"), deporte ("¿cuántos pasos das en un año?")
**Estado:** probando · **Puntuación:** 8/10 · **Creado:** 2026-12-17
**Música sugerida:** misterio o tension · **Sonidos:** cine o clasico

## Por qué funciona
- Dato del analista (`estadisticas/2026-12-17_dinero.md`, patrones 1 y 2): los 3 videos con más vistas del día (+25 M,
  +67 M, ~4 M; prensa, no verificado) se quedan con el público hasta el total; el de +25 M rompió porque la cifra
  **no alcanzaba** (expectativa vs realidad).
- El `contador` que sube mantiene al espectador; el giro en el número da comentarios ("yo hubiera…").

## Gancho de 3 s
- "Si ahorras un peso la primera semana, dos la segunda, tres la tercera… ¿cuánto tienes en diciembre?"
- "Esto cuesta de verdad una compra de diciembre a 12 meses… y nadie lo calcula."

## Estructura escena por escena (20–22 escenas, 180–195 palabras, 70–95 s)
| Bloque | Voz | Elementos (y ≥ 36) |
|---|---|---|
| Gancho 0–3 s | la regla del reto o la compra | `emoji` 🫙/💳 (y 55) + `titulo` "¿CUÁNTO?" (y 38), `impacto` |
| Apuesta | "Antes de seguir, di un número en tu cabeza." | `encuesta` con 2 rangos (sin revelar) |
| Regla clara | 2 escenas: cómo funciona, "cifras de ejemplo" | `lista` o `sello` |
| Conteo por tramos | semana 10 → 20 → 30 → 40: el `contador` sube por tramos | `contador` + `barra` |
| Expectativa vs realidad | "La mayoría dice ___. Casi nadie se acerca." | `comparar` (CREES / REAL) |
| Falso final | "Y falta lo más difícil: las últimas semanas." | ⏳ + `subida` |
| Revelación | la cifra exacta | `sello` grande con el número, `impacto` |
| Por qué | la matemática en una frase (sin promesas de rendimiento) | `titulo` |
| Interacción | "¿Cuánto habías dicho tú? Comenta tu número." | `comenta` |

## Interacción y CTA
- Palabra a comentar: el número que adivinaron (o "MÁS"/"MENOS"). CTA: `{"texto": "Comenta tu número", "sub": "¿te acercaste?"}`.

## Reglas
- Cifras de ejemplo marcadas como ejemplo; cuentas comprobables (escribir la operación en `textos.md`). Nada de
  "multiplica tu dinero", ni recomendar productos financieros.

## Historial
- 2026-12-17: creado (patrones 1 y 2 de dinero).
- 2026-12-20: variante deporte "creencia vs dato medido" (¿cuántos kg subes en Navidad? → 0,5 kg, NEJM 2000) con `kg`/báscula animada; sin promesas de peso. Patrón 1 de `estadisticas/2026-12-20_deporte.md`.

- **2026-12-27 (mejora):** variante de gancho "texto que se acerca" (small text zoom, analista 27-12 [NV]): 1.ª escena con un solo `titulo` (≤ 4 palabras, `tam` 200–240, `"anim": "pop"`, `"dur_entrada": 1.8`, `"camara": "in"`) que crece hasta llenar la pantalla mientras la voz nombra el tema. Se prueba en 1 de los 2 videos de cada nicho para comparar.
