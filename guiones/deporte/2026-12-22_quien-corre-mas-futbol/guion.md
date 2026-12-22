# GUION — ¿Quién corre más en un partido de futbol?

**Nicho:** deporte · **Modelo:** Top 3 cuenta regresiva (`modelos/general/top-3-ranking.md`) · **Video #2 de "Para hoy" (2026-12-22)**
**Escenas:** 22 · **Palabras de voz:** 189 · **Voz:** es-MX-JorgeNeural · **Música:** epico · **Sonidos:** cine

## Por qué la gente se queda
1. **Pregunta de bar:** todos tienen una opinión y quieren comprobarla (encuesta sin %).
2. **Cuenta regresiva 3 → 2 → 1** con sellos de km (≈9.7 → ≈10 → ≈11.6).
3. **Pista antes del 1** y **giro final** (el portero), anunciado desde la escena 3.
4. **Sin jugadores reales:** solo posiciones y emojis, sin nombres ni caras.
5. **Interacciones:** encuesta, "comenta YO", "comenta tu posición".

## Escena por escena
| # | VOZ | QUÉ SE VE | POR QUÉ FUNCIONA |
|---|---|---|---|
| 1 | ¿Quién **corre más** en un partido de futbol? | título "¿QUIÉN CORRE MÁS?" (y 38); emoji ⚽ (y 64) · impacto, fondo1 #0f3d1e | Pregunta que todos creen saber; se entiende en 2 s sin sonido. |
| 2 | **Top tres** por posición, de menos a más. | título "TOP 3" (y 40); emoji 🏟️ (y 66) | Promesa de cuenta regresiva: lo mejor va al final. |
| 3 | Y quédate al final: hay **un giro** que casi nadie espera. | emoji 🔒 (y 60) | Bucle abierto (el portero). |
| 4 | Antes, apuesta: ¿**delantero** o **mediocampista**? Comenta tu respuesta. | encuesta "¿Quién corre más?" ⚡ DELANTERO / 🔄 MEDIO (sin porcentajes, revelar 60) (y 52) | Interacción 1: elegir bando (encuesta sin porcentajes). |
| 5 | Los datos salen de **cámaras** que siguieron todo un Mundial. | sello 64 / PARTIDOS QATAR 2022 (y 50); emoji 🎥 (y 76) | Fuente creíble en pantalla (seguimiento óptico de todo el torneo). |
| 6 | Número tres: el **defensa central**. | título "#3" (y 40); emoji 🛡️ (y 66) · impacto | Arranca la cuenta regresiva. |
| 7 | Cuida su zona y sale poco. Corre cerca de **diez kilómetros**. | sello ≈9.7 KM / DEFENSA CENTRAL (y 50) | Cifra aproximada y menor que la del delantero, para que el orden del top se vea. |
| 8 | Es el que menos corre del campo… **sin contar a uno**. | emoji 🤔 (y 60) | Pista del giro final: mantiene el bucle. |
| 9 | Número dos: el **delantero**. | título "#2" (y 40); emoji ⚡ (y 66) · impacto | Segundo puesto. |
| 10 | Anda por los diez kilómetros, pero con más **carreras rápidas**. | sello ≈10 KM / CON MÁS SPRINTS (y 50); emoji 🏃 (y 76) | Matiz útil: no es solo distancia, también intensidad. |
| 11 | Si tú eras el que no regresaba a defender, comenta **YO**. | recuadro "Comenta YO" (arriba: ¿Eras tú? 👇) (y 54) | Interacción 2 con humor de cascarita. |
| 12 | Antes del uno, una pista: es el que **nunca descansa**. | emoji ⏳ (y 60) · subida | Pista antes del número uno (estructura del modelo). |
| 13 | Número uno: el **mediocampista**. | título "#1" (y 40); emoji 🔄 (y 66) · impacto, partículas chispas | Revelación del top. |
| 14 | Defiende, ataca, cubre a sus compañeros, **y vuelve**. | lista: 🛡️ Defiende, ⚔️ Ataca, 🤝 Cubre, 🔁 Vuelve (y 54) | Explica por qué corre más, en cuatro verbos. |
| 15 | Puede correr **casi doce** kilómetros por partido. | sello ≈11.6 KM / MEDIOCAMPISTA (y 50) | El número más alto del video (la voz dice "casi doce"). |
| 16 | Hasta **diecinueve por ciento** más que otras posiciones. | sello +19% / HASTA · VS OTRAS (y 52) | Dato del estudio del Mundial (8 a 19 %). |
| 17 | ¿Y el giro? El que **menos corre** de todos. | emoji 🥅 (y 60) · subida | Se cierra el bucle abierto de la escena 3. |
| 18 | El **portero**: entre cuatro y seis kilómetros. | sello 4-6 KM / PORTERO (y 52) · impacto | Giro: la posición que nadie metió al ranking. |
| 19 | Pero en un segundo tiene que **volar** de poste a poste. | emoji 🧤 (y 56); título "REFLEJOS" (y 78) | Defensa del portero: otro tipo de esfuerzo, explosivo. |
| 20 | No gana el que más corre. Gana el que corre **cuando toca**. | título "CUANDO TOCA" (y 52) · impacto | Frase citable. |
| 21 | ¿En qué posición juegas tú? Comenta **tu posición**. | recuadro "Comenta TU POSICIÓN" (arriba: ¿Y tú? 👇) (y 54) | Interacción 3: respuesta fácil y personal. |
| 22 | Y **guarda** el video para tu próxima reta. | emoji 📌 (y 60) | Guardado con motivo concreto. |

**CTA final:** "Comenta tu posición" / ¿dónde juegas? (2.5 s)

## Base de los datos
- Mundial Qatar 2022 (64 partidos, seguimiento óptico): los mediocampistas defensivos y centrales recorrieron entre 8 y 19 %
  más distancia total que otras posiciones; los defensas centrales, la menor de los jugadores de campo. Rango de las
  posiciones de campo: ~9.7 a ~11.6 km por partido (normalizado a 90 min).
- Portero: entre ~4 y ~6 km según el estudio (un análisis de fase final da ~4.06 km de media).
- Delantero: ~9.7 km en un análisis de eliminatorias; en el video se dice "anda por los diez".
Fuentes completas en `textos.md`. Cifras redondeadas y dichas como aproximadas ("cerca de", "casi", "entre").
