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
- **Temas distintos:** nada parecido a los guiones de los últimos 14 días del nicho (ya hubo: deporte — cansa más, lo que más pesa, lunes empiezo, voto, hack/prensa, pesado/ligero, un mes sin entrenar; curiosidades — pulpo, rayo en la arena, guepardo o berrendo; dinero — café diario, real o estafa, reto 52 semanas; inglés — 5 errores del español, primer día de trabajo).
- **Sonido distinto en cada video:** `musica` (11 ánimos), `sonidos` (5 paquetes) y, si queda bien, otra voz (`voz_edge`).
  Dos videos del mismo día nunca comparten la misma combinación música + paquete.

## Para hoy
(Lo escribe el modelador cada mañana: nicho → modelo, tema, música, paquete de sonidos, voz.)

**2026-12-22** · 8 modelos distintos · 8 músicas distintas · ninguna combinación música+paquete repetida hoy ni igual a las del 21-12 · ningún nicho repite su modelo del 21-12 · duelo solo en inglés · **temas atemporales o de enero/propósitos** (sirven hasta febrero): nada que venza el 25-12 o el 1-1, nada de "faltan X días" ni "2027" en el texto.
Todos: 180–195 palabras de voz (apuntar a ~185); elementos visuales con y ≥ 36 (subtítulos libres); datos con fuente en `textos.md`; lo no comprobado va como "teoría"/"muchos" o se quita; sin promesas financieras ni médicas; gancho que se entiende en 2 s sin sonido (patrón "experto" de Facebook), 1–2 hashtags.

| # | Nicho | Modelo | Tema concreto | Música | Sonidos | Voz edge |
|---|---|---|---|---|---|---|
| 1 | deporte | Rutina snack (`deporte/rutina-snack.md`) | "5 movimientos en 5 minutos junto a tu silla" (regreso a la oficina en enero): sentadilla a la silla, flexión inclinada en el escritorio, elevación de talones, plancha en el borde, marcha sentado; `contador` de 60 s por movimiento + `atleta`; sin promesas de salud ("si te duele, para"); distinto de la cobija del 17-12; cierre "guárdalo para mañana y comenta LISTO" | trap | clasico | es-VE-PaolaNeural |
| 2 | deporte | Top 3 cuenta regresiva (`general/top-3-ranking.md`) | "¿Quién corre más en un partido de futbol?" por posición: 3 defensa central, 2 delantero, 1 mediocampista (~10–13 km); giro: el portero, ~5–6 km; cancha dibujada + `contador` de km; rangos de FIFA / estudios de seguimiento (citar en `textos.md`, sin nombres ni caras de jugadores); cierre "¿en qué posición juegas tú? Comenta" | epico | cine | es-MX-JorgeNeural |
| 3 | dinero | "Lo estás haciendo mal" (`general/error-comun.md`) | "No saques efectivo con tu tarjeta de crédito": cajero dibujado + sello ❌ en el primer cuadro; comisión por disposición + intereses desde el día uno, sin periodo de gracia (Condusef); `contador` de comisión con montos "ejemplo"; qué SÍ hacer: usar débito o un fondo apartado; cierre "¿lo sabías? Comenta SÍ o NO" | tension | caricatura | es-MX-DaliaNeural |
| 4 | dinero | ¿Qué pasa si…? (`general/que-pasa-si.md`) | "¿Qué pasa si pagas primero tu deuda más chica?": dos montañas de deudas "ejemplo"; respuesta al final: método bola de nieve (motivación por victorias rápidas) contra avalancha (mayor tasa primero, menos intereses), ambos citados por Condusef; sin prometer cuánto ahorras; cierre "¿tú cuál usarías? Comenta BOLA o AVALANCHA" | motivacional | suave | es-US-AlonsoNeural |
| 5 | curiosidades | Cifra revelada al final (`dinero/cifra-revelada.md`) | "Un día en Venus dura más que su año": dos relojes girando (`contador`) — día sideral ~243 días terrestres, año ~225 días; giro: además gira al revés, el Sol sale por el oeste (NASA Science); cierre "¿lo sabías? Mándaselo a quien ame el espacio" | misterio | clasico | es-VE-SebastianNeural |
| 6 | curiosidades | ¿Mito o verdad? (`general/mito-o-verdad.md`) | "¿La miel nunca caduca?" → VERDAD (con matices): sello a medio caer en el primer cuadro; poca agua, acidez y peróxido de hidrógeno; tarros milenarios en tumbas egipcias (Smithsonian Magazine); matiz: si le entra humedad sí puede fermentar; cierre "Comenta MIEL si lo sabías" | alegre | cine | es-CO-SalomeNeural |
| 7 | ingles | Duelo "¿X o Y?" + IMAGINA (`deporte/duelo-imagina.md`) | "¿Since o for?": `marcador` por rondas con preguntas A/B; línea de tiempo de enero ("I have gone to the gym FOR three weeks" / "SINCE January"); for = duración, since = punto de inicio (Cambridge Dictionary); 3 rondas, la gente responde la letra; cierre "Comenta A o B en la última" | latino | 8bit | es-PE-AlexNeural |
| 8 | ingles | POV "Imagina que eres…" (`general/pov-imagina.md`) | "POV: le dices 'actually' a tu jefe gringo pensando que es 'actualmente'": falsos amigos actually (= en realidad → currently), embarrassed (≠ embarazada → pregnant), carpet (≠ carpeta → folder); sellos ❌/✅ y caras del jefe confundido; verificar en Cambridge; cierre "¿cuál te pasó? Comenta" | lofi | suave | es-US-PalomaNeural |

