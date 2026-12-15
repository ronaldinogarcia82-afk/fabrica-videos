#!/usr/bin/env python3
"""Sube un video a YouTube (Shorts si es vertical y < 3 min) con la API oficial YouTube Data v3.

Credenciales (una sola vez, ver publicar/COMO_CONECTAR.md):
  ~/.config/fabrica/youtube.json = {"client_id": "...", "client_secret": "...", "refresh_token": "..."}

Uso:
  python3 publicar/youtube.py video.mp4 --titulo "..." --descripcion "..." --tags gym,motivacion
        [--privacidad public|unlisted|private] [--programar 2026-12-16T18:00:00Z]
"""
import argparse, json, os, sys, urllib.parse, urllib.request

CRED = os.path.expanduser("~/.config/fabrica/youtube.json")


def access_token():
    c = json.load(open(CRED))
    data = urllib.parse.urlencode({"client_id": c["client_id"], "client_secret": c["client_secret"],
                                   "refresh_token": c["refresh_token"], "grant_type": "refresh_token"}).encode()
    r = urllib.request.urlopen("https://oauth2.googleapis.com/token", data)
    return json.load(r)["access_token"]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("video"); ap.add_argument("--titulo", required=True)
    ap.add_argument("--descripcion", default=""); ap.add_argument("--tags", default="")
    ap.add_argument("--privacidad", default="public"); ap.add_argument("--programar")
    a = ap.parse_args()
    if not os.path.exists(CRED):
        sys.exit(f"Faltan credenciales de YouTube en {CRED} (ver publicar/COMO_CONECTAR.md)")
    titulo = a.titulo if "#shorts" in a.titulo.lower() else (a.titulo[:90] + " #shorts")
    status = {"privacyStatus": a.privacidad, "selfDeclaredMadeForKids": False}
    if a.programar:
        status.update(privacyStatus="private", publishAt=a.programar)
    meta = {"snippet": {"title": titulo[:100], "description": a.descripcion,
                        "tags": [t for t in a.tags.split(",") if t], "categoryId": "17"},  # 17 = Deportes
            "status": status}
    tok = access_token()
    tam = os.path.getsize(a.video)
    req = urllib.request.Request(
        "https://www.googleapis.com/upload/youtube/v3/videos?uploadType=resumable&part=snippet,status",
        data=json.dumps(meta).encode(), method="POST",
        headers={"Authorization": f"Bearer {tok}", "Content-Type": "application/json; charset=UTF-8",
                 "X-Upload-Content-Type": "video/mp4", "X-Upload-Content-Length": str(tam)})
    url = urllib.request.urlopen(req).headers["Location"]
    with open(a.video, "rb") as fh:
        up = urllib.request.Request(url, data=fh.read(), method="PUT",
                                    headers={"Authorization": f"Bearer {tok}", "Content-Type": "video/mp4"})
        res = json.load(urllib.request.urlopen(up))
    print(json.dumps({"plataforma": "youtube", "id": res["id"],
                      "link": f"https://youtube.com/shorts/{res['id']}"}))


if __name__ == "__main__":
    main()
