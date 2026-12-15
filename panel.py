#!/usr/bin/env python3
"""Genera panel/index.html: la fábrica con sus agentes trabajando y el estado de cada video.
Uso: python3 panel.py   (luego se publica como artifact; ver CLAUDE.md)"""
import base64, csv, datetime, glob, html, json, os, subprocess

R = os.path.dirname(os.path.abspath(__file__))
CFG = json.load(open(os.path.join(R, "config.json")))
hoy = datetime.date.today().isoformat()


def ok(p):
    return os.path.exists(os.path.join(R, p))


def dur(p):
    try:
        return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p],
                                    capture_output=True, text=True).stdout.strip())
    except Exception:
        return 0


publicados = set()
pc = os.path.join(R, "salida", "publicados.csv")
if os.path.exists(pc):
    for row in csv.reader(open(pc)):
        if len(row) > 1:
            publicados.add(row[1])

videos = []
for gj in sorted(glob.glob(os.path.join(R, "guiones", "*", "*_*", "guion.json")), reverse=True):
    c = os.path.dirname(gj); g = json.load(open(gj))
    nicho = g.get("nicho", os.path.basename(os.path.dirname(c))); slug = g.get("slug", os.path.basename(c))
    mp4 = os.path.join(R, "salida", nicho, slug + ".mp4")
    okf = os.path.join(R, "salida", nicho, slug + ".ok")
    estado_ok = open(okf).read().strip() if os.path.exists(okf) else ""
    muestra = mp4.replace(".mp4", "_muestra.jpg")
    thumb = ""
    if os.path.exists(mp4):
        t = os.path.join("/tmp", f"thumb_{slug}.jpg")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "2.2", "-i", mp4, "-frames:v", "1", "-vf", "scale=180:-1", "-q:v", "6", t])
        if os.path.exists(t):
            thumb = "data:image/jpeg;base64," + base64.b64encode(open(t, "rb").read()).decode()
    pasos = [("Guion", True), ("Voz", os.path.exists(os.path.join(c, "voz.wav")) or os.path.exists(mp4)),
             ("Animación", os.path.exists(mp4)), ("Revisión", estado_ok.startswith("APROBADO")),
             ("Publicado", slug in publicados)]
    videos.append({"nicho": nicho, "slug": slug, "fecha": os.path.basename(c)[:10],
                   "gancho": g["escenas"][0]["voz"], "escenas": len(g["escenas"]),
                   "dur": round(dur(mp4)) if os.path.exists(mp4) else 0,
                   "pasos": pasos, "thumb": thumb, "rechazo": estado_ok if estado_ok.startswith("RECHAZ") else ""})

tend = sorted(glob.glob(os.path.join(R, "tendencias", "*.md")))
agentes = [
    ("cazador-tendencias", "Cazador de tendencias", "Busca lo que está viral hoy en cada nicho", len(tend), "reportes"),
    ("guionista", "Guionista", "Escribe historias con gancho de 3 s", len(videos), "guiones"),
    ("animador", "Animador", "Dibuja, pone voz y música, graba a 24 fps", sum(1 for v in videos if v["pasos"][2][1]), "videos"),
    ("editor", "Editor", "Revisa calidad antes de publicar", sum(1 for v in videos if v["pasos"][3][1]), "aprobados"),
    ("publicador", "Publicador", "Sube a TikTok, YouTube y Facebook", sum(1 for v in videos if v["pasos"][4][1]), "publicados"),
]
pend = []
for k, p in CFG.get("plataformas", {}).items():
    if "falta" in p.get("estado", ""):
        pend.append(f"{k.capitalize()}: {p['estado']} (ver publicar/COMO_CONECTAR.md)")
datos = {"hoy": hoy, "nichos": list(CFG["nichos"].keys()), "por_dia": CFG.get("videos_por_nicho_por_dia", 3),
         "videos": videos, "agentes": agentes, "pendientes": pend,
         "voz": CFG["voz"].get("edge", {}).get("nombre", ""), "generado": datetime.datetime.now().strftime("%Y-%m-%d %H:%M")}

plantilla = open(os.path.join(R, "panel", "plantilla_panel.html")).read()
js = json.dumps(datos, ensure_ascii=False).replace("</", "<\\/")
open(os.path.join(R, "panel", "index.html"), "w").write(plantilla.replace("/*DATOS*/null", js))
print(f"[panel] {len(videos)} videos -> panel/index.html")
