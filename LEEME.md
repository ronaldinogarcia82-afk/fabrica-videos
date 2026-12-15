# 🎬 Fábrica de videos — nicho DEPORTE

Sistema de agentes que investiga tendencias, escribe guiones, genera, edita y publica videos verticales.

## Equipo
- **cazador-tendencias**: revisa qué está viral y saca modelos para copiar la estructura.
- **guionista**: escribe el guion, el `proyecto.json` (para el editor) y el `escenas.json` (para el productor).
- **productor**: genera escenas, voz y música con IA (higgil), sin pasarse del presupuesto de `config.json`.
- **editor**: `editor/editar.py` arma el video con subtítulos karaoke, palabras en caja, zooms, flashes, CTA y música con ducking.
- **publicador**: TikTok, YouTube Shorts y Facebook Reels (ver `publicar/COMO_CONECTAR.md`).

## Cómo se usa (en Claude Code dentro de esta carpeta)
- "Haz los videos de hoy" → corre todo el flujo de `CLAUDE.md`.
- "Edita este video en estilo motion" + adjuntas el video → el editor lo hace.
- "Agrega el nicho X" → el cazador crea `nichos/X.md` y se suma a `config.json`.

## Probar el editor
```
python3 editor/editar.py guiones/prueba/proyecto.json --preview
```
