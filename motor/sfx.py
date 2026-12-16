#!/usr/bin/env python3
"""Efectos de sonido generados con código (sin derechos) y pista de efectos sincronizada al guion.

Efectos: whoosh (cortes), pop (aparece un dibujo), golpe (sellos/títulos), ding (comenta/encuesta),
tick (contadores), subida (tensión antes de una revelación), impacto (golpe grave de la revelación).
"""
import wave
import numpy as np

SR = 48000
rng = np.random.default_rng(3)


def _t(seg):
    return np.arange(int(seg * SR)) / SR


def whoosh(d=0.45):
    t = _t(d); n = rng.standard_normal(len(t))
    env = np.sin(np.pi * t / d) ** 2
    # filtro que barre de grave a agudo (aprox. con promedio móvil de ancho variable)
    out = np.zeros_like(n); acc = 0.0
    for i, v in enumerate(n):
        a = 0.02 + 0.25 * (i / len(n)); acc += a * (v - acc); out[i] = acc
    return out * env * 1.6


def pop():
    t = _t(0.12)
    return np.sin(2 * np.pi * (900 - 2500 * t) * t) * np.exp(-t * 45) * 0.7


def golpe():
    t = _t(0.5)
    cuerpo = np.sin(2 * np.pi * (120 * np.exp(-t * 8) + 45) * t) * np.exp(-t * 7)
    ruido = rng.standard_normal(len(t)) * np.exp(-t * 35) * 0.35
    return (cuerpo + ruido) * 0.9


def ding():
    t = _t(0.7)
    return (np.sin(2 * np.pi * 1318 * t) + 0.5 * np.sin(2 * np.pi * 1975 * t)) * np.exp(-t * 6) * 0.35


def tick():
    t = _t(0.04)
    return np.sin(2 * np.pi * 2400 * t) * np.exp(-t * 120) * 0.35


def subida(d=1.6):
    t = _t(d)
    tono = np.sin(2 * np.pi * (200 + 600 * (t / d) ** 2) * t) * 0.25
    ruido = rng.standard_normal(len(t)) * 0.12
    return (tono + ruido) * (t / d) ** 2


def impacto():
    t = _t(1.4)
    sub = np.sin(2 * np.pi * (60 * np.exp(-t * 2) + 32) * t) * np.exp(-t * 2.2)
    g = golpe()
    return sub + np.pad(g, (0, len(t) - len(g)))


SONIDOS = {"whoosh": whoosh, "pop": pop, "golpe": golpe, "ding": ding, "tick": tick, "subida": subida, "impacto": impacto}


def eventos_desde_guion(g):
    """Lista (segundo, efecto, volumen) a partir del guion con tiempos."""
    ev = []
    for i, e in enumerate(g["escenas"]):
        if i > 0:
            ev.append((e["ini"] - 0.18, "whoosh", 0.45))
        if e.get("subida"):
            ev.append((e["ini"] - 1.5, "subida", 0.55))
        if e.get("impacto"):
            ev.append((e["ini"], "impacto", 0.9))
        for el in e.get("elementos", []):
            t0 = e["ini"] + el.get("en", 0)
            tipo, anim = el.get("tipo"), el.get("anim")
            if el.get("sfx") == "no":
                continue
            if el.get("sfx"):
                ev.append((t0, el["sfx"], 0.6))
            elif tipo in ("sello",) or anim == "golpe":
                ev.append((t0 + 0.12, "golpe", 0.7))
            elif tipo == "titulo":
                ev.append((t0 + 0.05, "golpe", 0.45))
            elif tipo in ("comenta", "encuesta", "notif", "marcador"):
                ev.append((t0, "ding", 0.6))
            elif tipo == "contador":
                dur = el.get("dur", 1.6)
                for k in range(int(dur / 0.09)):
                    ev.append((t0 + k * 0.09, "tick", 0.35))
            elif tipo in ("emoji", "atleta", "maquina", "nube", "comparar", "lista", "celular", "barra"):
                ev.append((t0, "pop", 0.4))
            if tipo == "celular":
                for k, _ in enumerate(el.get("mensajes", [])):
                    ev.append((t0 + 0.4 + k * el.get("cada", 0.9), "pop", 0.35))
            if tipo == "lista":
                for k, _ in enumerate(el.get("items", [])):
                    ev.append((t0 + k * el.get("cada", 0.7), "pop", 0.35))
    if g.get("cta"):
        ev.append((g["cta"]["ini"], "ding", 0.6))
    return ev


def pista(g, salida):
    n = int((g["total"] + 2) * SR)
    mix = np.zeros(n)
    cache = {}
    for seg, nombre, vol in eventos_desde_guion(g):
        if nombre not in SONIDOS:
            continue
        s = cache.setdefault(nombre, SONIDOS[nombre]())
        a = max(0, int(seg * SR)); b = min(n, a + len(s))
        mix[a:b] += s[: b - a] * vol
    mix = mix[: int(g["total"] * SR)]
    mix = np.tanh(mix * 1.2) * 0.8
    with wave.open(salida, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((mix * 32767).astype(np.int16).tobytes())
    return salida
