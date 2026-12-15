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
