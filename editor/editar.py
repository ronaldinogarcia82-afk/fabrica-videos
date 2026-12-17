#!/usr/bin/env python3
"""
EDITOR AUTOMATICO DE VIDEOS VERTICALES (9:16)

Toma un proyecto JSON (escenas + voz + musica) y saca un video listo para
Reels / TikTok / Shorts con:
  - subtitulos palabra por palabra (estilo karaoke) con palabras clave resaltadas en caja
  - zoom lento en cada escena (alterna acercar / alejar) + "punch" al inicio
  - flash blanco en cada corte
  - titulo gigante opcional (ej. "CRUDO") y burbuja de comentario como gancho
  - marca de agua / logo arriba a la izquierda
  - llamado a la accion (CTA) al final
  - musica que baja sola cuando habla la voz (ducking) + volumen normalizado

Uso:
  python3 editor/editar.py proyecto.json            -> salida/<nombre>.mp4
  python3 editor/editar.py proyecto.json --preview  -> ademas guarda una imagen de muestra
"""
import json, os, re, subprocess, sys, shutil, tempfile, unicodedata
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1080, 1920, 30
FONTS = {
    "bold": "/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf",
    "semi": "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf",
    "serif": "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf",
}
ESTILOS = {
    # estilo del video de referencia 1 (personaje 3D motivacional)
    "motivacional": dict(pos=0.18, size=66, color_viejo=(215, 215, 225), color_nuevo=(255, 255, 255),
                          caja=(59, 130, 246), max_palabras=7),
    # estilo del video de referencia 2 (persona hablando, edicion "motion")
    "motion": dict(pos=0.70, size=58, color_viejo=(255, 255, 255), color_nuevo=(255, 230, 0),
                   caja=(255, 70, 40), max_palabras=4),
}


def fuente(clave, size):
    return ImageFont.truetype(FONTS[clave], size)


def sh(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        sys.stderr.write(" ".join(cmd) + "\n" + r.stderr[-3000:])
        raise SystemExit("ffmpeg fallo")
    return r.stdout


def duracion(path):
    out = sh(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path])
    return float(out.strip())


def limpiar(p):
    return unicodedata.normalize("NFKD", p).encode("ascii", "ignore").decode().lower().strip("¿?¡!.,;:…\"'")


# ---------------------------------------------------------------- tiempos
def calcular_tiempos(proy, base):
    """Duracion de cada escena y momento de cada palabra.
    Prioridad: tiempos.json (de transcripcion) > 'inicio' en escenas > reparto proporcional."""
    escenas = proy["escenas"]
    voz = proy.get("voz")
    total = proy.get("duracion")
    if voz:
        total = duracion(os.path.join(base, voz)) + 0.6
    if not total:
        total = sum(e.get("duracion", 3.0) for e in escenas)

    fijas = [e.get("duracion") for e in escenas]
    if all(fijas) and not voz:
        durs = fijas
    else:
        pesos = [max(len(e.get("texto", "").split()), 2) + 1 for e in escenas]
        resto = total - sum(d for d in fijas if d)
        libres = sum(p for p, d in zip(pesos, fijas) if not d) or 1
        durs = [d if d else resto * p / libres for p, d in zip(pesos, fijas)]

    t = 0.0
    palabras = []  # (inicio, fin, palabra, escena_idx, idx_en_escena)
    for i, (e, d) in enumerate(zip(escenas, durs)):
        e["_ini"], e["_fin"] = t, t + d
        ws = e.get("texto", "").split()
        if ws:
            util = d * 0.85
            pesos = [len(w) + 3 for w in ws]
            s = sum(pesos)
            tw = t + 0.12
            for j, (w, p) in enumerate(zip(ws, pesos)):
                dw = util * p / s
                palabras.append([tw, tw + dw, w, i, j])
                tw += dw
        t += d

    tj = os.path.join(base, "tiempos.json")
    if os.path.exists(tj):  # tiempos reales palabra por palabra (whisper u otro)
        reales = json.load(open(tj))
        if len(reales) == len(palabras):
            for p, r in zip(palabras, reales):
                p[0], p[1] = r["inicio"], r["fin"]
    return durs, total, palabras


# ---------------------------------------------------------------- dibujo
def caption_png(ws, actual, resaltar, est, ruta):
    """Dibuja la frase hasta la palabra 'actual' (incluida)."""
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    f_b, f_s = fuente("bold", est["size"]), fuente("semi", est["size"])
    visibles = ws[: actual + 1]
    # partir en lineas que quepan
    lineas, linea, ancho_max = [], [], W - 160
    for k, w in enumerate(visibles):
        prueba = " ".join(x for _, x in linea + [(k, w)])
        if linea and f_b.getlength(prueba) > ancho_max:
            lineas.append(linea); linea = []
        linea.append((k, w))
    if linea: lineas.append(linea)
    lh = int(est["size"] * 1.32)
    y = int(H * est["pos"]) - (len(lineas) - 1) * lh // 2
    sombra = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ds = ImageDraw.Draw(sombra)
    d = ImageDraw.Draw(img)
    for linea in lineas:
        esp = f_b.getlength(" ")
        anchos = [(f_b if k == actual else f_s).getlength(w) for k, w in linea]
        x = (W - (sum(anchos) + esp * (len(linea) - 1))) / 2
        for (k, w), aw in zip(linea, anchos):
            f = f_b if k == actual else f_s
            col = est["color_nuevo"] if k == actual else est["color_viejo"]
            if limpiar(w) in resaltar:
                pad = 10
                caja = [x - pad, y - 4, x + aw + pad, y + est["size"] + 14]
                d.rounded_rectangle(caja, radius=10, fill=est["caja"] + (90,), outline=est["caja"] + (255,), width=4)
                for cx, cy in [(caja[0], caja[1]), (caja[2], caja[1]), (caja[0], caja[3]), (caja[2], caja[3])]:
                    d.rectangle([cx - 5, cy - 5, cx + 5, cy + 5], fill=(255, 255, 255, 255))
                col = (255, 255, 255)
            ds.text((x + 3, y + 4), w, font=f, fill=(0, 0, 0, 200))
            d.text((x, y), w, font=f, fill=col + (255,))
            x += aw + esp
        y += lh
    sombra = sombra.filter(ImageFilter.GaussianBlur(6))
    Image.alpha_composite(sombra, img).save(ruta)


def vacio_png(ruta):
    Image.new("RGBA", (W, H), (0, 0, 0, 0)).save(ruta)


def titulo_png(texto, ruta):
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    size = 230
    f = fuente("serif", size)
    while f.getlength(texto) > W - 80:
        size -= 10; f = fuente("serif", size)
    x = (W - f.getlength(texto)) / 2
    d.text((x, int(H * 0.22)), texto, font=f, fill=(255, 255, 255, 235))
    img.save(ruta)


def comentario_png(usuario, texto, ruta):
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    f1, f2 = fuente("semi", 30), fuente("bold", 44)
    x0, y0, x1 = 90, int(H * 0.16), W - 90
    # partir texto
    lineas, l = [], ""
    for w in texto.split():
        if f2.getlength((l + " " + w).strip()) > x1 - x0 - 160:
            lineas.append(l); l = w
        else:
            l = (l + " " + w).strip()
    lineas.append(l)
    y1 = y0 + 90 + 56 * len(lineas) + 30
    sombra = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(sombra).rounded_rectangle([x0 + 6, y0 + 10, x1 + 6, y1 + 10], 34, fill=(0, 0, 0, 120))
    img = Image.alpha_composite(sombra.filter(ImageFilter.GaussianBlur(12)), img); d = ImageDraw.Draw(img)
    d.rounded_rectangle([x0, y0, x1, y1], 34, fill=(255, 255, 255, 250))
    d.ellipse([x0 + 30, y0 + 30, x0 + 100, y0 + 100], fill=(180, 190, 205, 255))
    d.text((x0 + 125, y0 + 30), usuario + "  ·  3 d", font=f1, fill=(120, 120, 130, 255))
    for i, l in enumerate(lineas):
        d.text((x0 + 125, y0 + 76 + 56 * i), l, font=f2, fill=(20, 20, 25, 255))
    d.text((x0 + 125, y1 - 46), "Responder", font=fuente("semi", 26), fill=(140, 140, 150, 255))
    img.save(ruta)


def cta_png(texto, sub, ruta):
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    f, fs = fuente("bold", 92), fuente("semi", 38)
    while f.getlength(texto) > W - 120:
        f = fuente("bold", f.size - 6)
    y = int(H * 0.60)
    pad = 40
    tw = f.getlength(texto)
    d.rounded_rectangle([(W - tw) / 2 - pad, y - 30, (W + tw) / 2 + pad, y + f.size + 40], 30, fill=(0, 0, 0, 170))
    d.text(((W - tw) / 2, y), texto, font=f, fill=(255, 255, 255, 255))
    if sub:
        d.text(((W - fs.getlength(sub)) / 2, y + f.size + 70), sub, font=fs, fill=(255, 255, 255, 230))
    img.save(ruta)


def marca_png(texto, ruta):
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    f = fuente("bold", 40)
    d.text((54, 120), texto, font=f, fill=(255, 255, 255, 220), stroke_width=2, stroke_fill=(0, 0, 0, 120))
    img.save(ruta)


# ---------------------------------------------------------------- video
def preparar_escena(src, dur, idx, tmp, zoom, color, desde=0):
    out = os.path.join(tmp, f"esc_{idx:02d}.mp4")
    z0, z1 = (1.0, 1.0 + zoom) if idx % 2 == 0 else (1.0 + zoom, 1.0)
    zexpr = f"({z0}+({z1}-{z0})*min(t/{dur:.3f},1))"
    # punch: pequeno golpe de zoom en el primer 0.25s
    zexpr = f"({zexpr}*(1+0.06*max(0,1-t/0.25)))"
    vf = (f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},"
          f"scale=w='trunc({W}*{zexpr}/2)*2':h='trunc({H}*{zexpr}/2)*2':eval=frame,"
          f"crop={W}:{H},fps={FPS},setsar=1,format=yuv420p")
    if src and src.lower().endswith((".png", ".jpg", ".jpeg", ".webp")):
        inp = ["-loop", "1", "-t", f"{dur:.3f}", "-i", src]
    elif src:
        inp = ["-ss", f"{desde:.3f}", "-stream_loop", "-1", "-t", f"{dur:.3f}", "-i", src]
    else:  # sin clip: fondo de color
        inp = ["-f", "lavfi", "-t", f"{dur:.3f}", "-i", f"color=c={color}:s={W}x{H}:r={FPS}"]
    sh(["ffmpeg", "-y", "-v", "error", *inp, "-vf", vf, "-an", "-r", str(FPS),
        "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", out])
    return out


def main():
    if len(sys.argv) < 2:
        print(__doc__); sys.exit(1)
    pj = os.path.abspath(sys.argv[1]); base = os.path.dirname(pj)
    proy = json.load(open(pj))
    for k in ("voz", "musica"):
        if proy.get(k) and not os.path.exists(os.path.join(base, proy[k])):
            print(f"[editor] aviso: falta {proy[k]}, se arma sin {k}")
            proy.pop(k)
    est = dict(ESTILOS[proy.get("estilo", "motivacional")])
    est.update(proy.get("ajustes_estilo", {}))
    resaltar = {limpiar(w) for e in proy["escenas"] for w in e.get("resaltar", [])}
    nombre = proy.get("nombre", os.path.splitext(os.path.basename(pj))[0])
    salida_dir = os.path.abspath(proy.get("salida", os.path.join(base, "..", "..", "salida")))
    os.makedirs(salida_dir, exist_ok=True)
    salida = os.path.join(salida_dir, nombre + ".mp4")
    tmp = tempfile.mkdtemp(prefix="edit_")

    durs, total, palabras = calcular_tiempos(proy, base)
    print(f"[editor] {len(proy['escenas'])} escenas, {total:.1f}s, {len(palabras)} palabras")

    # 1) escenas con zoom
    clips = []
    for i, (e, d) in enumerate(zip(proy["escenas"], durs)):
        src = os.path.join(base, e["clip"]) if e.get("clip") else None
        clips.append(preparar_escena(src, d, i, tmp, proy.get("zoom", 0.10), e.get("color", "0x0b1630"), e.get("desde", 0)))
    lista = os.path.join(tmp, "clips.txt")
    open(lista, "w").write("".join(f"file '{c}'\n" for c in clips))
    base_v = os.path.join(tmp, "base.mp4")
    sh(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", lista, "-c", "copy", base_v])

    # 2) subtitulos: una imagen por cada estado (palabra que aparece)
    cap_list, t_prev, n = [], 0.0, 0
    por_escena = {}
    for p in palabras:
        por_escena.setdefault(p[3], []).append(p)
    eventos = []  # (inicio, fin, ruta)
    for i, ps in por_escena.items():
        ws = [p[2] for p in ps]
        # bloques de max_palabras para que no se llene la pantalla
        mp = est["max_palabras"]
        for b0 in range(0, len(ws), mp):
            bloque = ps[b0:b0 + mp]
            bws = ws[b0:b0 + mp]
            for k, p in enumerate(bloque):
                fin = bloque[k + 1][0] if k + 1 < len(bloque) else (
                    ps[b0 + mp][0] if b0 + mp < len(ps) else proy["escenas"][i]["_fin"])
                ruta = os.path.join(tmp, f"cap_{n:04d}.png"); n += 1
                caption_png(bws, k, resaltar, est, ruta)
                eventos.append((p[0], fin, ruta))
    vac = os.path.join(tmp, "vacio.png"); vacio_png(vac)
    t = 0.0
    for ini, fin, ruta in sorted(eventos):
        if ini > t + 0.001:
            cap_list.append((vac, ini - t)); t = ini
        cap_list.append((ruta, max(fin - ini, 0.04))); t = max(t, fin)
    if total > t: cap_list.append((vac, total - t))
    cl = os.path.join(tmp, "caps.txt")
    with open(cl, "w") as fh:
        for r, d in cap_list:
            fh.write(f"file '{r}'\nduration {d:.3f}\n")
        fh.write(f"file '{cap_list[-1][0]}'\n")
    caps_v = os.path.join(tmp, "caps.mov")
    sh(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", cl, "-vf", f"fps={FPS},format=rgba",
        "-c:v", "qtrle", caps_v])

    # 3) capas extra (marca, titulo, comentario, cta)
    capas = []  # (png, inicio, fin)
    if proy.get("marca"):
        r = os.path.join(tmp, "marca.png"); marca_png(proy["marca"], r); capas.append((r, 0, total))
    if proy.get("titulo_grande"):
        tg = proy["titulo_grande"]; r = os.path.join(tmp, "titulo.png"); titulo_png(tg["texto"], r)
        capas.append((r, tg.get("desde", 0), tg.get("hasta", 3)))
    if proy.get("comentario_gancho"):
        cg = proy["comentario_gancho"]; r = os.path.join(tmp, "coment.png")
        comentario_png(cg.get("usuario", "usuario"), cg["texto"], r)
        capas.append((r, 0, cg.get("hasta", 2.5)))
    if proy.get("cta"):
        c = proy["cta"]; r = os.path.join(tmp, "cta.png"); cta_png(c["texto"], c.get("sub", ""), r)
        capas.append((r, total - c.get("segundos", 2.5), total))

    # 4) armar filtro
    inputs = ["-i", base_v, "-i", caps_v]
    fc, ult = [], "[0:v]"
    cortes = [e["_ini"] for e in proy["escenas"][1:]]
    if proy.get("flash", True) and cortes:
        en = "+".join(f"between(t,{c:.3f},{c + 0.08:.3f})" for c in cortes)
        fc.append(f"{ult}drawbox=c=white@0.85:t=fill:enable='{en}'[f0]"); ult = "[f0]"
    fc.append(f"{ult}[1:v]overlay=0:0:format=auto[c0]"); ult = "[c0]"
    for j, (png, a, b) in enumerate(capas):
        inputs += ["-loop", "1", "-t", f"{total:.3f}", "-i", png]
        k = j + 2
        fade = f"[{k}:v]format=rgba,fade=t=in:st={a:.2f}:d=0.2:alpha=1[l{j}]"
        fc.append(fade)
        fc.append(f"{ult}[l{j}]overlay=0:0:enable='between(t,{a:.3f},{b:.3f})'[o{j}]"); ult = f"[o{j}]"
    fc.append(f"{ult}format=yuv420p[v]")

    # audio
    idx = sum(1 for x in inputs if x == "-i")
    aud = []
    if proy.get("voz"):
        inputs += ["-i", os.path.join(base, proy["voz"])]; iv = idx; idx += 1
        aud.append(f"[{iv}:a]aresample=48000,volume=1.0,asplit=2[voz][voz_sc]")
    if proy.get("musica"):
        inputs += ["-stream_loop", "-1", "-i", os.path.join(base, proy["musica"])]; im = idx; idx += 1
        vol = proy.get("volumen_musica", 0.35)
        aud.append(f"[{im}:a]aresample=48000,volume={vol},afade=t=out:st={total - 1.5:.2f}:d=1.5[mus]")
    if proy.get("voz") and proy.get("musica"):
        aud.append("[mus][voz_sc]sidechaincompress=threshold=0.04:ratio=8:attack=20:release=400[mduck]")
        aud.append("[voz][mduck]amix=inputs=2:normalize=0,loudnorm=I=-14:TP=-1.5[a]")
    elif proy.get("voz"):
        aud.append("[voz]loudnorm=I=-14:TP=-1.5[a]")
    elif proy.get("musica"):
        aud.append("[mus]loudnorm=I=-14:TP=-1.5[a]")
    fc += aud
    mapa = ["-map", "[v]"] + (["-map", "[a]"] if aud else [])
    sh(["ffmpeg", "-y", "-v", "error", *inputs, "-filter_complex", ";".join(fc), *mapa,
        "-t", f"{total:.3f}", "-r", str(FPS), "-c:v", "libx264", "-preset", "medium", "-crf", "19",
        "-profile:v", "high", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2",
        "-movflags", "+faststart", salida])
    print(f"[editor] listo -> {salida}")
    if "--preview" in sys.argv:
        prev = salida.replace(".mp4", "_muestra.png")
        sh(["ffmpeg", "-y", "-v", "error", "-i", salida, "-vf",
            f"fps={6 / total:.4f},scale=270:-1,tile=6x1", "-frames:v", "1", prev])
        print(f"[editor] muestra -> {prev}")
    shutil.rmtree(tmp, ignore_errors=True)


if __name__ == "__main__":
    main()
