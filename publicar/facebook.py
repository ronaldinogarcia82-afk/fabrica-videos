#!/usr/bin/env python3
"""Publica un Reel en una página de Facebook con la Graph API oficial (video_reels).

Credenciales (una sola vez, ver publicar/COMO_CONECTAR.md):
  ~/.config/fabrica/facebook.json = {"page_id": "...", "page_token": "<token de página de larga duración>"}

Uso:
  python3 publicar/facebook.py video.mp4 --descripcion "texto #hashtags"
"""
import argparse, json, os, sys, urllib.parse, urllib.request

CRED = os.path.expanduser("~/.config/fabrica/facebook.json")
G = "https://graph.facebook.com/v21.0"


def post(url, params=None, data=None, headers=None):
    if params:
        url += "?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, data=data if data is not None else b"", method="POST", headers=headers or {})
    return json.load(urllib.request.urlopen(req))


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("video"); ap.add_argument("--descripcion", default="")
    a = ap.parse_args()
    if not os.path.exists(CRED):
        sys.exit(f"Faltan credenciales de Facebook en {CRED} (ver publicar/COMO_CONECTAR.md)")
    c = json.load(open(CRED)); page, tok = c["page_id"], c["page_token"]
    ini = post(f"{G}/{page}/video_reels", {"upload_phase": "start", "access_token": tok})
    vid = ini["video_id"]
    with open(a.video, "rb") as fh:
        datos = fh.read()
    post(f"https://rupload.facebook.com/video-upload/v21.0/{vid}", data=datos,
         headers={"Authorization": f"OAuth {tok}", "offset": "0", "file_size": str(len(datos))})
    fin = post(f"{G}/{page}/video_reels", {"upload_phase": "finish", "video_id": vid, "video_state": "PUBLISHED",
                                          "description": a.descripcion, "access_token": tok})
    print(json.dumps({"plataforma": "facebook", "id": vid, "ok": fin.get("success"),
                      "link": f"https://www.facebook.com/reel/{vid}"}))


if __name__ == "__main__":
    main()
