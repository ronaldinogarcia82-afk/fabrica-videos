# Catálogo de modelos (lo mantiene el `modelador`)

| Modelo | Nichos | Estado | Nota | Música / sonidos sugeridos | Archivo |
|---|---|---|---|---|---|
| Duelo "¿X o Y?" + IMAGINA | todos | probando | 8 | epico, tension / clasico | `modelos/deporte/duelo-imagina.md` |
| Historia de transformación | deporte, dinero | probando | 7 | triste→motivacional / clasico | `modelos/deporte/historia-transformacion.md` |
| ¿Mito o verdad? | todos | probando | 7 | retro, alegre / 8bit | `modelos/general/mito-o-verdad.md` |
| Top 3 cuenta regresiva | todos | probando | 7 | epico, trap / cine | `modelos/general/top-3-ranking.md` |
| POV "Imagina que eres…" | todos | probando | 7 | cinematico, lofi / suave | `modelos/general/pov-imagina.md` |
| "Lo estás haciendo mal" | deporte, dinero, inglés | probando | 7 | tension, latino / caricatura | `modelos/general/error-comun.md` |
| ¿Qué pasa si…? (respuesta al final) | curiosidades, deporte, dinero | probando | 8 | cinematico, misterio / suave, cine | `modelos/general/que-pasa-si.md` |
| Cifra revelada al final | dinero, curiosidades, deporte | probando | 8 | misterio, tension / cine | `modelos/dinero/cifra-revelada.md` |
| No digas X, di Y | inglés (y dinero, deporte) | probando | 8 | latino, alegre / 8bit | `modelos/ingles/no-digas-di.md` |
| Rutina snack (story tease + rutina corta) | deporte | probando | 7 | trap, motivacional / clasico | `modelos/deporte/rutina-snack.md` |
| Reto de 30 días | deporte, dinero, inglés | probando | 7 | motivacional / clasico | `modelos/general/reto-30-dias.md` |

## Reglas de variedad (las aplica el modelador cada día)
- Los videos del día usan **modelos distintos** entre sí; un mismo nicho no repite el modelo del día anterior.
- **Temas distintos:** nada parecido a los guiones de los últimos 14 días del nicho (ya hubo: deporte — cansa más, lo que más pesa, lunes empiezo, voto, hack/prensa, pesado/ligero, un mes sin entrenar; curiosidades — pulpo; dinero — café diario).
- **Sonido distinto en cada video:** `musica` (11 ánimos), `sonidos` (5 paquetes) y, si queda bien, otra voz (`voz_edge`).
  Dos videos del mismo día nunca comparten la misma combinación música + paquete.

## Para hoy
(Lo escribe el modelador cada mañana: nicho → modelo, tema, música, paquete de sonidos, voz.)

**2026-12-17** · 8 modelos distintos · 8 músicas distintas · ninguna combinación música+paquete repetida · duelo solo en curiosidades (deporte lo usó el 16-12).
Todos: 180–195 palabras de voz (60–98 s); elementos visuales con y ≥ 36 (subtítulos libres); datos de dinero/curiosidades con fuente en `textos.md`.

| # | Nicho | Modelo | Tema concreto | Música | Sonidos | Voz edge |
|---|---|---|---|---|---|---|
| 1 | deporte | Rutina snack (`deporte/rutina-snack.md`) | "6 am, 2 grados y no sales de la cobija": 10 min de piernas sin equipo en la sala (arco de invierno) | trap | clasico | es-CO-GonzaloNeural |
| 2 | deporte | "Lo estás haciendo mal" (`general/error-comun.md`) | Calentar con frío: estirar quieto antes de entrenar vs calentamiento dinámico de 5 min | tension | caricatura | es-MX-JorgeNeural |
| 3 | dinero | Cifra revelada (`dinero/cifra-revelada.md`) | Reto de las 52 semanas (1, 2, 3… pesos por semana): ¿cuánto juntas? → $1,378 (la mayoría adivina mucho menos) | misterio | cine | es-US-AlonsoNeural |
| 4 | dinero | ¿Mito o verdad? → "¿Real o estafa?" (`general/mito-o-verdad.md`) | 3 mensajes de diciembre (bono navideño, paquete retenido, premio de aguinaldo) y las 3 señales de estafa | retro | 8bit | es-MX-DaliaNeural |
| 5 | curiosidades | ¿Qué pasa si…? (`general/que-pasa-si.md`) | ¿Qué pasa si un rayo cae en la arena? → se funde y queda un tubo de vidrio (fulgurita) | cinematico | suave | es-VE-SebastianNeural |
| 6 | curiosidades | Duelo ¿X o Y? + IMAGINA, variante carrera (`deporte/duelo-imagina.md`) | ¿Guepardo o berrendo en una carrera de 5 km? → gana el berrendo (velocidad sostenida) | epico | cine | es-PE-AlexNeural |
| 7 | ingles | No digas X, di Y (`ingles/no-digas-di.md`) | 5 errores de traducir del español: explain me, I am agree, I have 20 years, depend of, I have a doubt (el peor al final) | latino | 8bit | es-CO-SalomeNeural |
| 8 | ingles | POV "Imagina que eres…" (`general/pov-imagina.md`) | POV: tu primer día de trabajo en EE. UU. — cover my shift, clock in, call in sick, I'm running late, day off | lofi | suave | es-US-PalomaNeural |
