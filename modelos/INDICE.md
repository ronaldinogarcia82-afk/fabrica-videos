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

**2026-12-20** · 8 modelos distintos · 8 músicas distintas · ninguna combinación música+paquete repetida ni igual a las del 17-12 · ningún nicho repite su modelo del 17-12 · duelo solo en inglés.
Todos: 180–195 palabras de voz (60–98 s); elementos visuales con y ≥ 36 (subtítulos libres); datos de dinero/curiosidades/deporte con fuente en `textos.md`; sin promesas financieras ni médicas.

| # | Nicho | Modelo | Tema concreto | Música | Sonidos | Voz edge |
|---|---|---|---|---|---|---|
| 1 | deporte | Cifra revelada (`dinero/cifra-revelada.md`) | "¿Cuántos kilos subes en Navidad?": la gente cree ~2,3 kg, el estudio midió ~0,5 kg (Yanovski et al., NEJM 2000); báscula + sello MITO, cierre "¿tú cuánto subes? Comenta" | misterio | caricatura | es-PE-AlexNeural |
| 2 | deporte | Top 3 cuenta regresiva (`general/top-3-ranking.md`) | "17 de enero, el día popular en que se abandonan los propósitos": 3 razones (y no es flojera); la mayoría no pasa del primer mes (AP) — abandono, no "empezar el lunes" | trap | cine | es-MX-JorgeNeural |
| 3 | dinero | ¿Qué pasa si…? variante contador que baja (`general/que-pasa-si.md`) | "¿Qué pasa con tu aguinaldo en 7 días?": lunes→domingo con sellos de precio (montos "ejemplo"), giro: el predial/refrendo de enero (Publimetro 8-12-2026; Milenio) | tension | clasico | es-VE-PaolaNeural |
| 4 | dinero | Historia de transformación (`deporte/historia-transformacion.md`) | "El efecto sentirse rico en diciembre": personaje propio, saldo que sube en dic y cae en ene; explicar el sesgo, sin regañar ni aconsejar inversión (El Financiero CR) | lofi | 8bit | es-CO-GonzaloNeural |
| 5 | curiosidades | ¿Mito o verdad? (`general/mito-o-verdad.md`) | "¿Coca-Cola inventó a Santa vestido de rojo?" → MITO: ya vestía de rojo antes de 1931; los anuncios de Sundblom (1931) solo lo popularizaron; la propia FAQ de Coca-Cola lo admite. Santa dibujado propio, sin logos | retro | cine | es-US-AlonsoNeural |
| 6 | curiosidades | POV "Imagina que eres…" (`general/pov-imagina.md`) | "POV: eres un reno y llevas 3 meses sin sol": tus ojos pasan de dorados (verano) a azules (invierno) para ver en la oscuridad (Stokkan et al., Proc. R. Soc. B, 2013) | epico | suave | es-PE-CamilaNeural |
| 7 | ingles | Duelo ¿X o Y? + IMAGINA, variante "¿cuál y cuándo?" (`deporte/duelo-imagina.md`) | "¿Merry Christmas o Happy Holidays?" (+ Season's Greetings): rondas por contexto (amigo, jefe, tarjeta); sin ganador único; "Happy Christmas" = británico, no error (verificar en Cambridge) | alegre | caricatura | es-MX-DaliaNeural |
| 8 | ingles | Reto de 30 días (`general/reto-30-dias.md`) | "Tu propósito 2027 en inglés, día 1": set a goal, cut down on, kick a habit, stick to, give up en lista de celular que se tacha; cierre will (decisión) vs going to (plan) | motivacional | clasico | es-VE-SebastianNeural |
