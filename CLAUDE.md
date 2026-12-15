# FÁBRICA DE NICHOS — Director general

Produce videos verticales (9:16, 15–35 s) para TikTok, Reels, YouTube Shorts y Facebook, para varios nichos
a la vez. **Nichos activos (`config.json`): deporte, dinero, curiosidades → 3 videos por nicho al día = 9.**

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

## El equipo (`.claude/agents/`)
| Paso | Agente | Entrega |
|---|---|---|
| 1 | `cazador-tendencias` | `tendencias/<nicho>_<fecha>.md`: qué está viral y 5 modelos para copiar |
| 2 | `guionista` | `guiones/<nicho>/<fecha>_<slug>/guion.json` + `textos.md` |
| 3 | `animador` | `salida/<nicho>/<slug>.mp4` revisado (+ `.ok`) |
| 4 | `editor` | revisión final de calidad; edita grabaciones crudas en estilo "motion" |
| 5 | `publicador` | sube a TikTok / YouTube / Facebook o deja la lista en `salida/PENDIENTES.md` |
| opc. | `productor` | modo premium con clips de IA que **gastan créditos** (solo si `modo_premium_creditos.activo`) |

## Flujo diario ("haz los videos de hoy" o la tarea programada)
1. `cazador-tendencias` para cada nicho (pueden ir en paralelo).
2. `guionista`: 3 guiones por nicho con el reporte de hoy.
3. `animador`: primero todos con `--sin-voz` para revisar; luego con voz (`fabrica.py lote <fecha>`).
   La voz Edge no tiene cuota; con Gemini hay ~10 voces al día. No rehagas voces sin necesidad.
4. `editor` revisa los MP4 finales; `publicador` publica o deja pendientes.
5. Resumen en `salida/REPORTE_<fecha>.md` y commit + push al repositorio (guiones, textos, reportes;
   los MP4 no se suben a git).
6. **Panel de la fábrica:** `python3 panel.py` genera `panel/index.html` (agentes trabajando, videos y su estado).
   Luego se republica el artefacto con `publish_files` (slug en `config.json` → `panel.slug`; pide la versión
   actual con `get_artifact` y pásala como `base_version`; archivo `panel/index.html` como `index.html`).
   Un video cuenta como "Revisión" cuando existe `salida/<nicho>/<slug>.ok`, y como "Publicado" cuando está en
   `salida/publicados.csv`.

## Reglas
- Guías de cada nicho en `nichos/<nicho>.md`; catálogo visual en `motor/ELEMENTOS.md`.
- Se copia la **estructura** de lo viral (gancho, ritmo, formato), nunca el contenido, personajes ni marca de otros.
- Datos verificables en dinero y curiosidades; nada de promesas médicas o financieras.
- Para agregar un nicho: crear `nichos/<nicho>.md` y su entrada en `config.json` → `nichos`.
