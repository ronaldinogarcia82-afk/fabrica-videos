#!/usr/bin/env python3
"""Anota en panel/videos.json la página (artifact) donde están los videos de un día.
Uso: python3 panel_pagina.py AAAA-MM-DD https://claude.ai/artifact/...   (luego: python3 panel.py)"""
import glob, json, os, sys
R = os.path.dirname(os.path.abspath(__file__))
fecha, url = sys.argv[1], sys.argv[2]
REG = os.path.join(R, "panel", "videos.json"); reg = json.load(open(REG))
n = 0
for g in glob.glob(os.path.join(R, "guiones", "*", f"{fecha}_*", "guion.json")):
    j = json.load(open(g)); k = f"{j['nicho']}_{j['slug']}"
    if k in reg:
        reg[k]["pagina"] = url; n += 1
json.dump(reg, open(REG, "w"), ensure_ascii=False, indent=0)
print(f"[panel] {n} videos del {fecha} -> {url}")
