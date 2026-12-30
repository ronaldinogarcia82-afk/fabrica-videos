#!/usr/bin/env python3
"""FÁBRICA DE NICHOS — de guion a MP4 sin gastar créditos.

  animación : motor/plantilla.html grabada cuadro por cuadro (24 fps, 1080x1920) con motor/grabar.js
  voz       : Gemini TTS, voz "Sulafat" (motor/voz.py) — una sola llamada por video, guardada en caché
  música    : generada con código (motor/musica.py), sin derechos de autor
  unir      : ffmpeg (voz + música con ducking + volumen normalizado)

Uso:
  python3 fabrica.py hacer guiones/<nicho>/<carpeta>      -> salida/<nicho>/<slug>.mp4
  python3 fabrica.py lote [AAAA-MM-DD]                    -> todos los guiones de esa fecha sin video
  python3 fabrica.py hacer <carpeta> --sin-voz            -> prueba sin gastar voces (ritmo calculado)
  python3 fabrica.py hacer <carpeta> --rehacer-voz        -> vuelve a pedir la voz
"""
import datetime, glob, json, os, re, subprocess, sys, unicodedata, zlib

RAIZ = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(RAIZ, "motor"))
import voz as VOZ        # noqa: E402
import musica as MUS     # noqa: E402
import sfx as SFX        # noqa: E402

CFG = json.load(open(os.path.join(RAIZ, "config.json")))


def sh(cmd, **kw):
    r = subprocess.run(cmd, capture_output=True, text=True, **kw)
    if r.returncode != 0:
        sys.stderr.write(r.stdout[-2000:] + r.stderr[-3000:])
        raise SystemExit(f"falló: {' '.join(cmd[:3])}")
    return r.stdout + r.stderr


def duracion(p):
    return float(sh(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p]).strip())


def norm(w):
    return unicodedata.normalize("NFKD", w).encode("ascii", "ignore").decode().lower().strip("¿?¡!.,;:…\"'()")


def silencios(wav):
    out = sh(["ffmpeg", "-v", "info", "-i", wav, "-af", "silencedetect=noise=-38dB:d=0.22", "-f", "null", "-"])
    ini = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", out)]
    fin = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", out)]
    return [(a + b) / 2 for a, b in zip(ini, fin)]


def tiempos_exactos(g, vt):
    """Usa los tiempos reales de cada palabra que da la voz (Edge)."""
    esc = g["escenas"]; inicio = g.get("respiro_inicial", 0.25)
    for i, (e, v) in enumerate(zip(esc, vt["escenas"])):
        sig = vt["escenas"][i + 1]["ini"] if i + 1 < len(esc) else v["fin"] + 0.3
        e["ini"], e["fin"] = (0 if i == 0 else v["ini"] - 0.12 + inicio), sig - 0.12 + inicio
        ws, pv = e["voz"].split(), v["palabras"]
        res = {norm(x) for x in e.get("resaltar", [])}
        e["palabras"] = []
        j = 0
        for k, w in enumerate(ws):
            # busca la siguiente palabra de la voz que coincida; si no, reparte
            m = next((q for q in range(j, min(j + 3, len(pv))) if norm(pv[q]["w"]) and norm(w).startswith(norm(pv[q]["w"])[:3])), None)
            if m is not None:
                a, b = pv[m]["ini"], pv[m]["fin"]; j = m + 1
            else:
                a = e["palabras"][-1]["fin"] - inicio if e["palabras"] else v["ini"]; b = a + 0.25
            e["palabras"].append({"w": w, "ini": round(a + inicio, 3), "fin": round(b + inicio, 3), "resaltar": norm(w) in res})
    cta = g.get("cta")
    extra = cta.get("segundos", 2.5) if cta else 0.8
    g["total"] = round(esc[-1]["fin"] + extra, 3)
    esc[-1]["fin"] = g["total"]
    if cta:
        cta["ini"] = round(g["total"] - extra, 3)
    return g


def tiempos(g, wav):
    """Reparte la voz entre escenas (cortes en los silencios) y las palabras dentro de cada escena."""
    if wav:
        vtj = os.path.join(os.path.dirname(wav), "voz_tiempos.json")
        if os.path.exists(vtj) and os.path.getmtime(vtj) >= os.path.getmtime(wav) - 5:
            vt = json.load(open(vtj))
            if len(vt["escenas"]) == len(g["escenas"]):
                return tiempos_exactos(g, vt)
    esc = g["escenas"]
    textos = [e["voz"] for e in esc]
    chars = [max(len(t), 1) for t in textos]
    if wav:
        total_voz = duracion(wav)
        pausas = silencios(wav)
    else:  # sin voz: ritmo de lectura ~15 caracteres por segundo
        total_voz = sum(chars) / g.get("caracteres_por_seg", 12.5) + 0.35 * len(esc)
        pausas = []
    acum, cortes = 0, []
    for c in chars[:-1]:
        acum += c
        objetivo = total_voz * acum / sum(chars)
        if pausas:
            cerca = min(pausas, key=lambda p: abs(p - objetivo))
            if abs(cerca - objetivo) < 1.2 and (not cortes or cerca > cortes[-1] + 0.5):
                objetivo = cerca
        cortes.append(objetivo)
    inicio = g.get("respiro_inicial", 0.25)
    limites = [0] + cortes + [total_voz]
    for i, e in enumerate(esc):
        a, b = limites[i] + inicio, limites[i + 1] + inicio
        e["ini"], e["fin"] = (0 if i == 0 else a), b
        ws = e["voz"].split()
        res = {norm(x) for x in e.get("resaltar", [])}
        pes = [len(w) + 2 for w in ws]
        util = (b - a) * 0.92
        t = a
        e["palabras"] = []
        for w, p in zip(ws, pes):
            d = util * p / sum(pes)
            e["palabras"].append({"w": w, "ini": round(t, 3), "fin": round(t + d, 3), "resaltar": norm(w) in res})
            t += d
    cta = g.get("cta")
    extra = cta.get("segundos", 2.5) if cta else 0.8
    g["total"] = round(esc[-1]["fin"] + extra, 3)
    esc[-1]["fin"] = g["total"]
    if cta:
        cta["ini"] = round(g["total"] - extra, 3)
    return g


def hacer(carpeta, sin_voz=False, rehacer_voz=False):
    carpeta = os.path.abspath(carpeta)
    g = json.load(open(os.path.join(carpeta, "guion.json")))
    nicho = g.get("nicho", CFG.get("nicho_activo", "general"))
    ncfg = CFG["nichos"].get(nicho, {})
    g.setdefault("marca", ncfg.get("marca", CFG.get("marca", "")))
    g.setdefault("tema", ncfg.get("tema", {}))
    slug = g.get("slug", os.path.basename(carpeta))
    print(f"\n=== {nicho} / {slug} ===")

    # 1) voz (una llamada por video, en caché)
    wav = os.path.join(carpeta, "voz.wav")
    if sin_voz:
        wav_usar = None
    else:
        externa = [f for f in ("voz.mp3", "voz.m4a", "voz_externa.wav") if os.path.exists(os.path.join(carpeta, f))]
        if externa and (rehacer_voz or not os.path.exists(wav)):  # voz hecha con otro proveedor
            sh(["ffmpeg", "-y", "-v", "error", "-i", os.path.join(carpeta, externa[0]), "-ac", "1", "-ar", "24000", "-af",
                "silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse", wav])
        prov = g.get("voz_proveedor", ncfg.get("voz_proveedor", CFG["voz"].get("proveedor_activo", "edge")))
        if prov == "edge" and (rehacer_voz or not os.path.exists(wav)):
            ve = CFG["voz"].get("edge", {})
            VOZ.generar_edge(g["escenas"], carpeta, voz=g.get("voz_edge", ncfg.get("voz_edge", ve.get("nombre", "es-MX-JorgeNeural"))),
                             rate=g.get("voz_velocidad", ve.get("velocidad", "-12%")), pitch=g.get("voz_tono", ve.get("tono", "-8Hz")),
                             pausa=g.get("pausa", ve.get("pausa", 0.35)))
        if prov == "gemini" and (rehacer_voz or not os.path.exists(wav)):
            texto = "\n\n".join(e["voz"] for e in g["escenas"])
            VOZ.generar(texto, wav, voz=g.get("voz_nombre", ncfg.get("voz", CFG["voz"]["gemini"]["nombre"])),
                        estilo=g.get("voz_estilo", ncfg.get("voz_estilo", CFG["voz"]["gemini"]["estilo"])))
        wav_usar = wav

    # 2) tiempos
    g = tiempos(g, wav_usar)
    tj = os.path.join(carpeta, "guion_tiempos.json")
    json.dump(g, open(tj, "w"), ensure_ascii=False, indent=1)
    print(f"[tiempos] {len(g['escenas'])} escenas, {g['total']:.1f}s")

    # 3) animación
    anim = os.path.join(carpeta, "animacion.mp4")
    print(sh(["node", os.path.join(RAIZ, "motor", "grabar.js"), tj, anim, "--fps", str(CFG.get("fps", 24))]).strip())

    # 4) música
    mus = os.path.join(carpeta, "musica.wav")
    semilla = zlib.crc32(slug.encode()) % 10000
    MUS.generar(g.get("musica", ncfg.get("musica", "motivacional")), g["total"], mus, semilla)

    # 4b) efectos de sonido sincronizados
    efx = os.path.join(carpeta, "efectos.wav")
    SFX.pista(g, efx)

    # 5) unir
    sal_dir = os.path.join(RAIZ, "salida", nicho); os.makedirs(sal_dir, exist_ok=True)
    salida = os.path.join(sal_dir, slug + ".mp4")
    vol = g.get("volumen_musica", 0.28 if wav_usar else 0.6)
    if wav_usar:
        fc = (f"[1:a]aresample=48000,adelay={int(g.get('respiro_inicial', .25) * 1000)}:all=1,asplit=2[v][vs];"
              f"[2:a]aresample=48000,volume={vol}[m];[m][vs]sidechaincompress=threshold=0.03:ratio=6:attack=15:release=350[md];"
              f"[3:a]aresample=48000,volume={g.get('volumen_efectos', 0.55)}[fx];"
              f"[v][md][fx]amix=inputs=3:normalize=0,loudnorm=I=-14:TP=-2.5,aresample=48000,alimiter=limit=0.68:attack=2:release=60:level=0,volume=-1dB,afade=t=in:d=0.02,aformat=channel_layouts=mono,pan=stereo|c0=c0|c1=c0[a]")
        ins = ["-i", anim, "-i", wav_usar, "-i", mus, "-i", efx]
    else:
        fc = (f"[1:a]aresample=48000,volume={vol}[m];[2:a]aresample=48000,volume={g.get('volumen_efectos', 0.55)}[fx];"
              f"[m][fx]amix=inputs=2:normalize=0,loudnorm=I=-14:TP=-2.5,aresample=48000,alimiter=limit=0.68:attack=2:release=60:level=0,volume=-1dB,afade=t=in:d=0.02,aformat=channel_layouts=mono,pan=stereo|c0=c0|c1=c0[a]")
        ins = ["-i", anim, "-i", mus, "-i", efx]
    sh(["ffmpeg", "-y", "-v", "error", *ins, "-filter_complex", fc, "-map", "0:v", "-map", "[a]",
        "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2", "-t", f"{g['total']:.3f}", "-movflags", "+faststart", salida])
    # hoja de muestra para revisión rápida
    sh(["ffmpeg", "-y", "-v", "error", "-i", salida, "-vf", f"fps={8 / g['total']:.4f},scale=240:-1,tile=8x1",
        "-frames:v", "1", salida.replace(".mp4", "_muestra.jpg")])
    print(f"[fabrica] LISTO -> {salida}")
    return salida


def lote(fecha=None):
    fecha = fecha or datetime.date.today().isoformat()
    hechos = []
    for gj in sorted(glob.glob(os.path.join(RAIZ, "guiones", "*", f"{fecha}_*", "guion.json"))):
        c = os.path.dirname(gj)
        g = json.load(open(gj))
        n = g.get("nicho", "general"); s = g.get("slug", os.path.basename(c))
        if os.path.exists(os.path.join(RAIZ, "salida", n, s + ".mp4")):
            continue
        try:
            hechos.append(hacer(c))
        except SystemExit as e:
            print(f"[fabrica] ERROR en {c}: {e}")
    print(f"\n[fabrica] {len(hechos)} videos hechos")


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a or a[0] not in ("hacer", "lote"):
        print(__doc__); sys.exit(1)
    if a[0] == "hacer":
        hacer(a[1], "--sin-voz" in a, "--rehacer-voz" in a)
    else:
        lote(a[1] if len(a) > 1 and not a[1].startswith("-") else None)
