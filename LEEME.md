# 🎬 Fábrica de nichos — videos virales sin gastar créditos

Agentes que investigan tendencias, escriben guiones, animan, revisan y publican videos verticales
para **deporte, dinero y curiosidades** (3 por nicho al día).

| Parte | Con qué |
|---|---|
| Animación | `motor/plantilla.html` (página web animada) grabada cuadro por cuadro, 24 fps, 1080x1920 |
| Voz | Microsoft Edge "Jorge" gratis (o Gemini "Sulafat" con clave) |
| Música | generada con código, sin derechos de autor |
| Unir | ffmpeg |

## Uso rápido
```bash
python3 fabrica.py hacer guiones/deporte/2026-12-15_cansa-mas            # un video
python3 fabrica.py hacer guiones/deporte/2026-12-15_cansa-mas --sin-voz  # prueba sin gastar voz
python3 fabrica.py lote 2026-12-15                                        # todos los del día
```
Con Claude Code en esta carpeta: **"haz los videos de hoy"** (ver `CLAUDE.md`).

## Carpetas
- `.claude/agents/` — investigador-redes, analista-viral, modelador, guionista, animador, editor, publicador, productor (premium)
- `nichos/` — guía de estilo de cada nicho · `motor/ELEMENTOS.md` — qué se puede dibujar
- `guiones/<nicho>/<fecha>_<slug>/` — guion.json + textos.md · `salida/<nicho>/` — videos finales
- `editor/editar.py` — edición estilo "motion" de grabaciones propias
- `publicar/` — YouTube, Facebook y cómo conectar cuentas (`COMO_CONECTAR.md`)

Requisitos: `pip install -r requirements.txt`, Node + Playwright (Chromium), ffmpeg.
