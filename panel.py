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
pc = os.path.join(R, "publicacion", "publicados.csv")
if os.path.exists(pc):
    for row in csv.reader(open(pc)):
        if len(row) > 1:
            publicados.add(row[2] if len(row) > 2 else row[1])

REG = os.path.join(R, "panel", "videos.json")   # videos ya subidos al panel (sobrevive entre sesiones)
reg = json.load(open(REG)) if os.path.exists(REG) else {}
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
    clave = f"{nicho}_{slug}"
    if os.path.exists(mp4):
        reg[clave] = {**reg.get(clave, {}), "archivo": f"videos/{clave}.mp4", "dur": round(dur(mp4)), "thumb": thumb}
    elif clave in reg:                      # el MP4 está en otra sesión, pero ya se subió al panel
        thumb = thumb or reg[clave].get("thumb", "")
    pasos = [("Guion", True), ("Voz", os.path.exists(os.path.join(c, "voz.wav")) or os.path.exists(mp4)),
             ("Animación", os.path.exists(mp4) or clave in reg), ("Revisión", estado_ok.startswith("APROBADO")),
             ("Publicado", slug in publicados)]
    arch = reg.get(clave, {}).get("archivo", "")
    if os.path.exists(mp4):
        arch = f"videos/{nicho}_{slug}.mp4"; dest = os.path.join(R, "panel", arch)
        if not os.path.exists(dest) or os.path.getmtime(dest) < os.path.getmtime(mp4):
            os.makedirs(os.path.dirname(dest), exist_ok=True)
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", mp4, "-c:v", "libx264", "-preset", "slow", "-crf", "32",
                            "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "128k", "-ar", "48000", "-ac", "2", "-movflags", "+faststart", dest])
        if os.path.exists(dest):
            reg[clave]["mb"] = round(os.path.getsize(dest) / 1048576, 1)
    videos.append({"nicho": nicho, "archivo": arch, "pagina": reg.get(clave, {}).get("pagina", ""),
                   "mb": reg.get(clave, {}).get("mb", 0), "slug": slug, "fecha": os.path.basename(c)[:10],
                   "gancho": g["escenas"][0]["voz"], "escenas": len(g["escenas"]),
                   "dur": round(dur(mp4)) if os.path.exists(mp4) else reg.get(clave, {}).get("dur", 0),
                   "pasos": pasos, "thumb": thumb, "rechazo": estado_ok if estado_ok.startswith("RECHAZ") else ""})

REPO = "https://github.com/ronaldinogarcia82-afk/fabrica-videos/tree/main/"


def archivos(patron):
    fs = [f for f in glob.glob(os.path.join(R, patron)) if not f.endswith(("LEEME.md",))]
    return sorted(fs, key=os.path.getmtime)


def ultimo(fs):
    return os.path.relpath(fs[-1], R) if fs else ""


inv, est, mod = archivos("investigacion/*.md"), archivos("estadisticas/*.md"), archivos("modelos/*/*.md")
rev = archivos("revisiones/*.md")
guiones = archivos("guiones/*/*_*/guion.json")
hechos = sum(1 for v in videos if v["pasos"][2][1]); aprob = sum(1 for v in videos if v["pasos"][3][1])
pub = sum(1 for v in videos if v["pasos"][4][1])
agentes = [
    dict(id="investigador-redes", nombre="Investigador", hace="Mira qué funciona hoy en Facebook, Instagram, TikTok y YouTube, y busca nichos nuevos.",
         pasos=["Busca reels virales por nicho", "Guarda 3–5 videos para analizar", "Propone nichos nuevos cada lunes"],
         carpeta="investigacion/", n=len(inv), unidad="reportes", ultimo=ultimo(inv)),
    dict(id="analista-viral", nombre="Analista", hace="Lee los números de los videos virales y los nuestros: vistas, comentarios, gancho, ritmo.",
         pasos=["Calcula la interacción de cada video", "Desarma los primeros 3 segundos", "Saca 3 patrones ganadores"],
         carpeta="estadisticas/", n=len(est), unidad="análisis", ultimo=ultimo(est)),
    dict(id="modelador", nombre="Modelador", hace="Convierte lo que funciona en modelos de video que se pueden repetir.",
         pasos=["Crea o mejora un modelo por patrón", "Le pone nota y estado", "Elige el modelo de hoy por nicho"],
         carpeta="modelos/", n=len([m for m in mod if "INDICE" not in m]), unidad="modelos", ultimo=ultimo(mod)),
    dict(id="guionista", nombre="Guionista", hace="Escribe cada guion con el modelo de hoy: gancho de 3 s, preguntas y giro final.",
         pasos=["Elige un tema que no se repita", "Escribe ~190 palabras, 22 escenas", "Deja textos para cada red"],
         carpeta="guiones/", n=len(guiones), unidad="guiones", ultimo=ultimo(guiones)),
    dict(id="animador", nombre="Animador", hace="Pone la voz, dibuja y anima cada escena, y le agrega música y efectos.",
         pasos=["Voz Jorge con tiempo por palabra", "El navegador graba 24 cuadros/s", "Mezcla voz, música y efectos"],
         carpeta="motor/", n=hechos, unidad="videos", ultimo="motor/plantilla.html"),
    dict(id="editor", nombre="Editor", hace="Revisa cada video antes de publicar: duración, volumen, textos tapados.",
         pasos=["Mira fotogramas clave", "Mide el volumen", "Aprueba o devuelve al animador"],
         carpeta="revisiones/", n=aprob, unidad="aprobados", ultimo=ultimo(rev)),
    dict(id="publicador", nombre="Publicador", hace="Sube los videos aprobados o los deja listos para tu permiso.",
         pasos=["Adapta el texto a cada red", "Publica si está permitido", "Anota el link para el analista"],
         carpeta="publicacion/", n=pub, unidad="publicados", ultimo="publicacion/PENDIENTES.md"),
]
for ag in agentes:
    ag["link"] = REPO + ag["carpeta"]
pend = []
for k, p in CFG.get("plataformas", {}).items():
    if "falta" in p.get("estado", ""):
        pend.append(f"{k.capitalize()}: {p['estado']} (ver publicar/COMO_CONECTAR.md)")
datos = {"hoy": hoy, "nichos": list(CFG["nichos"].keys()), "por_dia": CFG.get("videos_por_nicho_por_dia", 3),
         "videos": videos, "agentes": agentes, "pendientes": pend,
         "voz": CFG["voz"].get("edge", {}).get("nombre", ""), "generado": datetime.datetime.now().strftime("%Y-%m-%d %H:%M")}

videos.sort(key=lambda v: v["fecha"], reverse=True)
json.dump(reg, open(REG, "w"), ensure_ascii=False, indent=0)
plantilla = open(os.path.join(R, "panel", "plantilla_panel.html")).read()
js = json.dumps(datos, ensure_ascii=False).replace("</", "<\\/")
open(os.path.join(R, "panel", "index.html"), "w").write(plantilla.replace("/*DATOS*/null", js))
print(f"[panel] {len(videos)} videos -> panel/index.html")

# Página de un día: python3 panel.py dia AAAA-MM-DD  -> panel/dias/<fecha>/index.html (+ lista de archivos para publish_files)
import sys
if len(sys.argv) > 2 and sys.argv[1] == "dia":
    fecha = sys.argv[2]
    del_dia = [dict(v, pagina="") for v in videos if v["fecha"] == fecha and v["archivo"]]
    d = dict(datos, videos=del_dia, dia=fecha)
    out = os.path.join(R, "panel", "dias", fecha); os.makedirs(out, exist_ok=True)
    js = json.dumps(d, ensure_ascii=False).replace("</", "<\\/")
    open(os.path.join(out, "index.html"), "w").write(plantilla.replace("/*DATOS*/null", js).replace("<title>Fábrica de videos</title>", f"<title>Videos del {fecha}</title>"))
    archivos = [{"as": "index.html", "path": os.path.join(out, "index.html")}] + \
               [{"as": v["archivo"], "path": os.path.join(R, "panel", v["archivo"])} for v in del_dia]
    print(json.dumps(archivos, ensure_ascii=False))
    print(f"[panel] página del {fecha}: {len(del_dia)} videos, {sum(v['mb'] for v in del_dia):.0f} MB")
