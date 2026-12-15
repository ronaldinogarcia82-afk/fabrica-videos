#!/usr/bin/env python3
"""Voz en off con Google AI Studio (Gemini TTS). Voz por defecto: "Sulafat" (cálida, persuasiva).

La clave NO va en el código: la pone el proxy del entorno (secreto de red para
generativelanguage.googleapis.com, encabezado x-goog-api-key). Si corres esto en tu
propia computadora, define la variable GEMINI_API_KEY.

Uso: python3 motor/voz.py "texto" salida.wav [--voz Sulafat] [--estilo "Dilo con calidez..."]
Plan gratis: unas 10 voces al día, así que se genera UNA voz por video y se guarda en caché.
"""
import base64, json, os, subprocess, sys, urllib.request, urllib.error, wave

API = "https://generativelanguage.googleapis.com/v1beta"
MODELOS = ["gemini-2.5-flash-preview-tts", "gemini-2.5-pro-preview-tts"]


def _req(url, body=None):
    h = {"Content-Type": "application/json", "x-goog-api-key": os.environ.get("GEMINI_API_KEY", "proxy")}
    r = urllib.request.Request(url, data=json.dumps(body).encode() if body else None, headers=h,
                               method="POST" if body else "GET")
    return json.load(urllib.request.urlopen(r, timeout=180))


def modelo_tts():
    """Busca el modelo de voz disponible (los nombres cambian con el tiempo)."""
    try:
        ms = [m["name"].split("/")[-1] for m in _req(f"{API}/models?pageSize=200").get("models", [])
              if "tts" in m["name"]]
        flash = [m for m in ms if "flash" in m]
        if flash or ms:
            return sorted(flash or ms)[-1]
    except Exception:
        pass
    return MODELOS[0]


def generar(texto, salida, voz="Sulafat", estilo=None, modelo=None):
    modelo = modelo or modelo_tts()
    prompt = (estilo.strip() + "\n\n" if estilo else "") + texto
    body = {"contents": [{"parts": [{"text": prompt}]}],
            "generationConfig": {"responseModalities": ["AUDIO"],
                                 "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": voz}}}}}
    try:
        r = _req(f"{API}/models/{modelo}:generateContent", body)
    except urllib.error.HTTPError as e:
        msg = e.read().decode()[:400]
        raise SystemExit(f"[voz] Google respondió {e.code}: {msg}")
    parte = r["candidates"][0]["content"]["parts"][0]["inlineData"]
    pcm = base64.b64decode(parte["data"])
    rate = 24000
    if "rate=" in parte.get("mimeType", ""):
        rate = int(parte["mimeType"].split("rate=")[1].split(";")[0])
    with wave.open(salida, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(rate); w.writeframes(pcm)
    # recorta silencio al inicio y final
    tmp = salida + ".tmp.wav"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", salida, "-af",
                    "silenceremove=start_periods=1:start_threshold=-45dB,areverse,"
                    "silenceremove=start_periods=1:start_threshold=-45dB,areverse", tmp], check=True)
    os.replace(tmp, salida)
    print(f"[voz] {modelo} / {voz} -> {salida}")
    return salida


if __name__ == "__main__":
    a = sys.argv[1:]
    if len(a) < 2:
        print(__doc__); sys.exit(1)
    voz = a[a.index("--voz") + 1] if "--voz" in a else "Sulafat"
    est = a[a.index("--estilo") + 1] if "--estilo" in a else None
    generar(a[0], a[1], voz, est)


# ======================= VOZ GRATIS: Microsoft Edge (voces neuronales) =======================
# Sin clave. Servicio no oficial de "leer en voz alta" de Edge: si deja de funcionar, usa Gemini o voz propia.
# Da el tiempo exacto de cada palabra -> subtítulos perfectamente sincronizados.
def _norm(w):
    import unicodedata
    return unicodedata.normalize("NFKD", w).encode("ascii", "ignore").decode().lower().strip("¿?¡!.,;:…\"'()")


def edge_escena(texto, mp3, voz, rate, pitch):
    import asyncio, edge_tts
    proxy = os.environ.get("HTTPS_PROXY") or os.environ.get("https_proxy")
    if os.path.exists("/root/.ccr/ca-bundle.crt"):
        os.environ.setdefault("SSL_CERT_FILE", "/root/.ccr/ca-bundle.crt")
    palabras = []

    async def run():
        com = edge_tts.Communicate(texto, voz, rate=rate, pitch=pitch, boundary="WordBoundary", proxy=proxy)
        with open(mp3, "wb") as fh:
            async for ch in com.stream():
                if ch["type"] == "audio":
                    fh.write(ch["data"])
                elif ch["type"] == "WordBoundary":
                    palabras.append({"w": ch["text"], "ini": ch["offset"] / 1e7, "fin": (ch["offset"] + ch["duration"]) / 1e7})
    for intento in range(3):
        try:
            asyncio.run(run()); break
        except Exception as e:  # reintenta ante cortes de red
            if intento == 2:
                raise SystemExit(f"[voz] Edge falló: {e}")
    return palabras


def generar_edge(escenas, carpeta, voz="es-MX-JorgeNeural", rate="-12%", pitch="-8Hz", pausa=0.35):
    """Una pista por escena, unidas con pausas. Escribe voz.wav y voz_tiempos.json."""
    tmp = os.path.join(carpeta, "_voz"); os.makedirs(tmp, exist_ok=True)
    partes, info, t = [], [], 0.0
    SR = 24000
    for i, e in enumerate(escenas):
        mp3 = os.path.join(tmp, f"{i:02d}.mp3")
        pal = edge_escena(e["voz"], mp3, voz, rate, pitch)
        wav = os.path.join(tmp, f"{i:02d}.wav")
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", mp3, "-ac", "1", "-ar", str(SR), wav], check=True)
        with wave.open(wav) as w:
            pcm = w.readframes(w.getnframes()); dur = w.getnframes() / SR
        # recorta el silencio final que trae cada pista (deja 80 ms)
        fin_voz = (pal[-1]["fin"] + 0.08) if pal else dur
        pcm = pcm[: int(min(dur, fin_voz) * SR) * 2]; dur = len(pcm) / 2 / SR
        p = e.get("pausa_antes", pausa) if i else 0.0
        if e.get("subida"):
            p = max(p, 0.9)  # silencio dramático antes de una revelación
        partes.append(b"\x00\x00" * int(p * SR)); t += p
        info.append({"ini": round(t, 3), "fin": round(t + dur, 3),
                     "palabras": [{"w": x["w"], "ini": round(t + x["ini"], 3), "fin": round(t + x["fin"], 3)} for x in pal]})
        partes.append(pcm); t += dur
    salida = os.path.join(carpeta, "voz.wav")
    with wave.open(salida, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(b"".join(partes))
    json.dump({"proveedor": "edge", "voz": voz, "escenas": info}, open(os.path.join(carpeta, "voz_tiempos.json"), "w"), indent=1)
    import shutil; shutil.rmtree(tmp, ignore_errors=True)
    print(f"[voz] Edge {voz} ({rate}, {pitch}) -> {salida} ({t:.1f}s)")
    return salida
