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

**2026-12-23** · 8 modelos distintos · 8 músicas distintas · ninguna combinación música+paquete repetida hoy ni igual a las del 22-12 · ningún nicho repite su modelo del 22-12 · duelo solo en curiosidades · **temas atemporales**: nada de fechas, Navidad, Año Nuevo, "enero" ni "2027" en el texto.
Todos: 180–195 palabras de voz (apuntar a ~185); elementos visuales con y ≥ 36 (subtítulos libres); datos con fuente en `textos.md`; lo no comprobado va como "teoría"/"muchos" o se quita; sin promesas financieras ni médicas; gancho que se entiende en 2 s sin sonido; subtítulo/texto claro (en inglés: bilingüe), 1–2 hashtags.

| # | Nicho | Modelo | Tema concreto | Música | Sonidos | Voz edge |
|---|---|---|---|---|---|---|
| 1 | deporte | "Lo estás haciendo mal" (`general/error-comun.md`) | "Sentadilla: el error de las rodillas": `atleta` de perfil + sello ❌ en el primer cuadro; ❌ talones levantados / rodillas que se van hacia adentro → ✅ pie completo apoyado, rodillas en la línea de los pies, cadera hacia atrás (`comparar`); que la rodilla pase la punta del pie no es "malo" en sí (depende de cada cuerpo); sin promesas médicas: "si te duele, para y consulta"; fuente: guías de técnica de ACE / NSCA en `textos.md`; cierre "Comenta RODILLA si lo hacías así" | motivacional | caricatura | es-CO-GonzaloNeural |
| 2 | deporte | Cifra revelada al final (`dinero/cifra-revelada.md`) | "¿Cuántas horas tardan en llegar las agujetas?": `contador` de horas que sube y la cifra se revela al final (aparecen ~24 h y llegan al máximo ~24–72 h); giro: no son ácido láctico — el lactato se elimina en ~1 h; son microdaños musculares tras esfuerzo nuevo o excéntrico (DOMS; ACSM / revisión Cheung et al., Sports Med 2003); `atleta` sentado con `cara` triste; sin remedios milagro; cierre "¿te tocó subir escaleras así? Comenta AY" | trap | cine | es-PE-CamilaNeural |
| 3 | dinero | ¿Mito o verdad? (`general/mito-o-verdad.md`) | "El reto de los sobres, ¿funciona?": sobres dibujados que se llenan (`barra`) + sello a medio caer en el primer cuadro; veredicto prudente: "sirve para ver a dónde va tu dinero, no hace milagros" (método de presupuesto por categorías en efectivo; Condusef/BBVA como referencia); montos "ejemplo"; sin prometer cuánto ahorras; cierre "¿lo has probado? Comenta SOBRES" | retro | 8bit | es-MX-JorgeNeural |
| 4 | dinero | POV "Imagina que eres…" (`general/pov-imagina.md`) | "POV: se van a vivir juntos y toca repartir los gastos": 3 formas sin juzgar — 50/50, proporcional al sueldo, bolsa común (`lista` + `celular` con chat de pareja); montos "ejemplo", cada pareja decide; distinto de deudas y efectivo; cierre "¿cuál usan ustedes? Comenta 50, PROPORCIONAL o BOLSA" | lofi | clasico | es-VE-PaolaNeural |
| 5 | curiosidades | Duelo "¿X o Y?" + IMAGINA (`deporte/duelo-imagina.md`) | "¿El cielo es azul porque refleja el mar o por la luz del Sol?": `marcador` A=MAR vs B=LUZ, gana B; dispersión de Rayleigh: el aire dispersa más la luz azul (onda corta) que la roja; giro: al atardecer la luz cruza más aire y llega más naranja/roja (NASA Space Place / Met Office); `nube` "IMAGINA que eres un rayo de luz"; cierre "Comenta A o B antes de la respuesta" | epico | suave | es-US-AlonsoNeural |
| 6 | curiosidades | ¿Qué pasa si…? (`general/que-pasa-si.md`) | "¿Qué pasa con tus células en 7 años? ¿Eres otra persona?": respuesta al final — es un mito que todo se renueve cada 7 años: cada tejido tiene su ritmo (piel en semanas, glóbulos rojos ~4 meses) y muchas neuronas de la corteza y células del cristalino duran toda la vida (Spalding/Frisén, Cell 2005, carbono-14); `lista` de tejidos + `contador`; cierre "Mándaselo a quien dice que 'ya cambió'" | cinematico | cine | es-MX-DaliaNeural |
| 7 | ingles | No digas X, di Y (`ingles/no-digas-di.md`) | "No digas 'I lost the bus', di 'I missed the bus'": miss = no alcanzar/perderse algo (bus, clase, llamada) vs lose = extraviar o perder un partido (Cambridge Dictionary); sellos ❌/✅ y texto bilingüe en pantalla; 3 ejemplos y quiz de 5 s al final con `contador`; una sola regla; cierre "Comenta MISS o LOSE en la última" | alegre | caricatura | es-CO-SalomeNeural |
| 8 | ingles | Top 3 cuenta regresiva (`general/top-3-ranking.md`) | "3 frases en inglés de redes que ves todos los días": 3 "link in bio" (enlace en el perfil), 2 "DM me" (mándame mensaje privado), 1 "slide into the DMs" (escribirle a alguien por privado con interés; informal); `celular` con la frase + traducción bilingüe; verificar en Cambridge/Merriam-Webster; cierre "¿cuál otra no entiendes? Comenta" | latino | clasico | es-VE-SebastianNeural |
