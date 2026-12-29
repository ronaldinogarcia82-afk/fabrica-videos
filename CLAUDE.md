# FÁBRICA DE NICHOS — Director general

Produce videos verticales (9:16, 60–98 s para monetizar) para TikTok, Reels, YouTube Shorts y Facebook, para varios nichos
a la vez. **Nichos activos (`config.json`): deporte, dinero, curiosidades, ingles → 2 videos por nicho al día.**

Tú (Claude) eres el **director**. No le pidas cosas al dueño salvo lo que solo él puede dar
(autorizar cuentas, claves, o aprobar publicar si `publicar_sin_aprobacion` es false).

## Cómo se hace un video (sin gastar créditos)
| Parte | Con qué |
|---|---|
| Animación (dibujos, textos, celular, sellos de precio, contadores) | `motor/plantilla.html`, grabada cuadro por cuadro por un navegador (`motor/grabar.js`), 24 fps, 1080x1920 |
| Voz | **Gratis:** voz neuronal de Microsoft Edge "Jorge" (es-MX-JorgeNeural, grave y calmada), con tiempo exacto por palabra — `motor/voz.py`. Alternativa: Gemini "Sulafat" si `GEMINI_API_KEY` está configurada (`voz_proveedor: "gemini"`) |
| Música | generada con código, sin derechos de autor — `motor/musica.py` |
| Unir | ffmpeg (voz + música con ducking, volumen normalizado) — `fabrica.py` |

Comando: `python3 fabrica.py hacer guiones/<nicho>/<carpeta>` · Lote del día: `python3 fabrica.py lote`

## El equipo: 7 puestos en cadena (`.claude/agents/`)
Cada agente tiene su carpeta. Así se ve dónde está el trabajo de cada uno (también en el panel).

| Puesto | Agente | Qué hace | Dónde deja su trabajo |
|---|---|---|---|
| 1 | `investigador-redes` | Qué funciona hoy en Facebook, Instagram, TikTok y YouTube; nichos nuevos | `investigacion/<fecha>_<nicho>.md`, `investigacion/NICHOS_NUEVOS.md` |
| 2 | `analista-viral` | Números de los videos virales y de los nuestros → 3 patrones ganadores | `estadisticas/<fecha>_<nicho>.md`, `estadisticas/nuestros_videos.csv` |
| 3 | `modelador` | Convierte patrones en modelos de video reutilizables y elige el de hoy | `modelos/<nicho>/*.md`, `modelos/INDICE.md` |
| 4 | `guionista` | Escribe los guiones con el modelo elegido | `guiones/<nicho>/<fecha>_<slug>/` (guion.json, guion.md, textos.md) |
| 5 | `animador` | Voz, animación, música y efectos → video | `salida/<nicho>/<slug>.mp4` (no va a GitHub) |
| 6 | `editor` | Control de calidad; edita grabaciones del dueño | `salida/<nicho>/<slug>.ok`, `revisiones/<fecha>.md` |
| 7 | `publicador` | Publica o deja la lista de espera | `publicacion/PENDIENTES.md`, `publicacion/publicados.csv` |
| opc. | `productor` | Clips de IA que **gastan créditos** (solo si `modo_premium_creditos.activo`) | — |

## Flujo diario ("haz los videos de hoy" o la tarea programada, empieza 8:40 am)
1. `investigador-redes` por nicho (en paralelo).
2. `analista-viral` con los videos que encontró el investigador.
3. `modelador`: actualiza modelos y escribe "Para hoy" en `modelos/INDICE.md`.
4. `guionista`: **2 guiones por nicho** (`config.json` → `videos_por_nicho_por_dia`). **Cada video con modelo, tema, música,
   paquete de sonidos y (si conviene) voz distintos** — ver `modelos/INDICE.md` → "Reglas de variedad".
5. `animador`: primero `--sin-voz` para revisar; luego con voz (`fabrica.py lote <fecha>`).
6. `editor`: revisa cada MP4, escribe `.ok` y `revisiones/<fecha>.md`.
7. `publicador`: publica si está permitido; si no, `publicacion/PENDIENTES.md`.
8. `salida/REPORTE_<fecha>.md` y **videos para ver y descargar** (el panel principal está LLENO: no le subas más videos):
   - `python3 panel.py dia <fecha>` comprime los MP4 de hoy en `panel/videos/` y crea `panel/dias/<fecha>/index.html`;
     imprime la lista de archivos para `publish_files`.
   - Crea una página NUEVA para el día con `publish_files` (sin slug; título "Videos del <fecha>", icono video) con esa
     lista (máx. 64 MB por llamada: si se pasa, crea con los primeros y añade el resto con slug + base_version), y luego
     `declare_capabilities` con `{"downloads": true}` (botón Descargar).
   - `python3 panel_pagina.py <fecha> <url de la página>` y `python3 panel.py`: el panel principal muestra el enlace
     "Ver y descargar (página del día)" en cada video de ese día.
   - Republica SOLO `index.html` del panel principal (slug en `config.json` → `panel.slug`; `base_version` de `get_artifact`).
   - **Envía también los MP4 del día al dueño con SendUserFile** (lo pidió: quiere recibirlos directo).
   - Commit + push a main (sin MP4; `panel/videos.json` y `panel/dias/` sí van).
9. Una vez por semana (lunes): el investigador propone nichos nuevos en `investigacion/NICHOS_NUEVOS.md`.

## Reglas
- Guías de cada nicho en `nichos/<nicho>.md`; catálogo visual en `motor/ELEMENTOS.md`.
- Se copia la **estructura** de lo viral (gancho, ritmo, formato), nunca el contenido, personajes ni marca de otros.
- Datos verificables en dinero y curiosidades; nada de promesas médicas o financieras.
- Para agregar un nicho: crear `nichos/<nicho>.md` y su entrada en `config.json` → `nichos`.
