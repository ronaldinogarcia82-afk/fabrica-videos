#!/usr/bin/env python3
"""Música de fondo generada con código (sin derechos de autor). Cada video sale distinto (semilla).

Ánimos: motivacional | epico | misterio | alegre | triste | tension | lofi | trap | cinematico | retro | latino
La semilla cambia la tonalidad y el orden de los acordes: dos videos con el mismo ánimo no suenan igual.
Uso: python3 motor/musica.py <animo> <segundos> salida.wav [--semilla N]
"""
import sys, wave
import numpy as np

SR = 44100
NOTAS = {"C": 0, "C#": 1, "D": 2, "D#": 3, "E": 4, "F": 5, "F#": 6, "G": 7, "G#": 8, "A": 9, "A#": 10, "B": 11}
ANIMOS = {
    #            tónica  bpm  progresión (grados en semitonos, menor/mayor)     bombo  hat  arpegio
    "motivacional": ("A", 92, [(0, "m"), (8, "M"), (3, "M"), (10, "M")], True, False, True),
    "epico":        ("D", 100, [(0, "m"), (10, "M"), (8, "M"), (7, "M")], True, True, True),
    "misterio":     ("E", 78, [(0, "m"), (1, "M"), (0, "m"), (8, "M")], False, False, True),
    "alegre":       ("C", 112, [(0, "M"), (7, "M"), (9, "m"), (5, "M")], True, True, True),
    "triste":       ("F", 70, [(0, "m"), (8, "M"), (5, "m"), (7, "M")], False, False, True),
    "tension":      ("G", 120, [(0, "m"), (0, "m"), (1, "M"), (0, "m")], True, True, False),
    "lofi":         ("F", 76, [(0, "M"), (9, "m"), (5, "M"), (7, "M")], True, True, True),
    "trap":         ("C#", 140, [(0, "m"), (8, "M"), (10, "M"), (7, "m")], True, True, False),
    "cinematico":   ("D", 64, [(0, "m"), (5, "m"), (10, "M"), (8, "M")], False, False, True),
    "retro":        ("A", 126, [(0, "m"), (5, "m"), (7, "M"), (3, "M")], True, True, True),
    "latino":       ("A", 96, [(0, "m"), (8, "M"), (3, "M"), (10, "M")], True, True, True),
}
# cómo suena cada ánimo nuevo: ritmo de batería, timbre del arpegio, sub-bajo 808
ESTILO = {
    "lofi": {"ritmo": "lofi", "onda": "seno", "vinilo": True},
    "trap": {"ritmo": "trap", "onda": "seno", "bajo808": True},
    "cinematico": {"ritmo": "ninguno", "onda": "seno", "lento": True},
    "retro": {"ritmo": "4x4", "onda": "cuadrada"},
    "latino": {"ritmo": "dembow", "onda": "pluck"},
}


def hz(semi):  # semitonos desde A4
    return 440.0 * 2 ** (semi / 12)


def acorde(raiz, tipo):
    return [raiz, raiz + (3 if tipo == "m" else 4), raiz + 7]


def pad(freqs, n, rng):
    t = np.arange(n) / SR
    s = np.zeros(n)
    for f in freqs:
        for det in (-0.12, 0.0, 0.11):
            ff = f * 2 ** (det / 12)
            s += np.sin(2 * np.pi * ff * t + rng.random() * 6) * 0.5 + 0.25 * np.sin(4 * np.pi * ff * t)
    env = np.minimum(1, t / 0.6) * np.minimum(1, (n / SR - t) / 0.6)
    return s * env / (len(freqs) * 3)


def pluck(f, n):
    t = np.arange(n) / SR
    return (np.sin(2 * np.pi * f * t) + 0.3 * np.sin(4 * np.pi * f * t)) * np.exp(-t * 7)


def bombo(n):
    t = np.arange(n) / SR
    return np.sin(2 * np.pi * (50 + 90 * np.exp(-t * 30)) * t) * np.exp(-t * 9)


def hat(n, rng):
    t = np.arange(n) / SR
    return rng.standard_normal(n) * np.exp(-t * 60) * 0.25


def lowpass(x, a):
    y = np.empty_like(x); acc = 0.0
    for i in range(0, len(x), 512):  # por bloques: suficientemente rápido
        blk = x[i:i + 512]
        out = np.empty_like(blk)
        for j, v in enumerate(blk):
            acc += a * (v - acc); out[j] = acc
        y[i:i + 512] = out
    return y


def reverb(x):
    y = x.copy()
    for d, g in ((0.031, .5), (0.053, .4), (0.079, .33), (0.113, .27), (0.167, .2)):
        k = int(d * SR); y[k:] += x[:-k] * g
    return y


def cuadrada(f, n):
    t = np.arange(n) / SR
    return np.sign(np.sin(2 * np.pi * f * t)) * np.exp(-t * 7) * 0.5


def caja(n, rng):
    t = np.arange(n) / SR
    return (rng.standard_normal(n) * np.exp(-t * 22) * 0.5 + np.sin(2 * np.pi * 190 * t) * np.exp(-t * 30) * 0.4)


def generar(animo, segundos, salida, semilla=1):
    tonica, bpm, prog, conBombo, conHat, conArp = ANIMOS.get(animo, ANIMOS["motivacional"])
    est = ESTILO.get(animo, {})
    rng = np.random.default_rng(semilla)
    # variación por video: tonalidad (-2..+3 semitonos), orden de acordes, tempo ±4 %
    transp = int(rng.integers(-2, 4)); rot = int(rng.integers(0, len(prog)))
    prog = prog[rot:] + prog[:rot]
    bpm = bpm * (1 + rng.uniform(-0.04, 0.04))
    beat = 60 / bpm
    compas = int(4 * beat * SR)
    n = int((segundos + 1) * SR)
    mus = np.zeros(n); per = np.zeros(n)
    base = NOTAS[tonica] - 9 - 12 + transp  # relativo a A4, una octava abajo
    c = 0; pos = 0
    while pos < n:
        grado, tipo = prog[c % len(prog)]
        notas = acorde(base + grado, tipo)
        L = min(compas, n - pos)
        mus[pos:pos + L] += pad([hz(x) for x in notas], L, rng)[:L] * (1.2 if est.get("lento") else 0.9)
        if est.get("bajo808"):
            for k in (0, 3, 6):
                p0 = pos + int(k * beat / 2 * SR); m = min(int(beat * 1.2 * SR), n - p0)
                if m > 0:
                    tt = np.arange(m) / SR
                    per[p0:p0 + m] += np.sin(2 * np.pi * hz(base + grado - 12) * tt) * np.exp(-tt * 2.5) * 0.55
        mus[pos:pos + L] += np.sin(2 * np.pi * hz(base + grado - 12) * np.arange(L) / SR) * 0.18  # bajo
        if conArp:
            paso = int(beat / 2 * SR)
            patron = rng.permutation([0, 1, 2, 1, 2, 0, 2, 1])
            for k in range(8):
                p0 = pos + k * paso
                if p0 >= n: break
                m = min(int(0.6 * SR), n - p0)
                f = hz(notas[patron[k] % 3] + 12)
                onda = est.get("onda", "pluck")
                mus[p0:p0 + m] += (cuadrada(f, m) * 0.10 if onda == "cuadrada" else
                                   np.sin(2 * np.pi * f * np.arange(m) / SR) * np.exp(-np.arange(m) / SR * 5) * 0.14 if onda == "seno"
                                   else pluck(f, m) * 0.16)
        ritmo = est.get("ritmo", "base")
        if ritmo in ("dembow", "trap", "lofi", "4x4"):
            golpes = {"dembow": ([0, 2], [0.75, 1.5, 2.75, 3.5]), "trap": ([0, 2.5], [2]),
                      "lofi": ([0, 2.5], [1, 3]), "4x4": ([0, 1, 2, 3], [1, 3])}[ritmo]
            for b in golpes[0]:
                p0 = pos + int(b * beat * SR); m = min(int(0.4 * SR), n - p0)
                if m > 0 and c > 0: per[p0:p0 + m] += bombo(m) * 0.5
            for b in golpes[1]:
                p0 = pos + int(b * beat * SR); m = min(int(0.25 * SR), n - p0)
                if m > 0 and c > 0: per[p0:p0 + m] += caja(m, rng) * (0.3 if ritmo == "lofi" else 0.45)
            por_tiempo = 4 if ritmo == "trap" else 2          # hats: semicorcheas en trap, corcheas en el resto
            for k in range(4 * por_tiempo):
                h0 = pos + int(k * beat / por_tiempo * SR); hm = min(int(0.05 * SR), n - h0)
                if hm > 0: per[h0:h0 + hm] += hat(hm, rng) * (0.5 if ritmo == "lofi" else 0.8)
            pos += compas; c += 1
            continue
        for k in range(4):
            p0 = pos + int(k * beat * SR)
            if p0 >= n: break
            m = min(int(0.4 * SR), n - p0)
            if conBombo and c > 0: per[p0:p0 + m] += bombo(m) * 0.5
            if conHat:
                h0 = p0 + int(beat / 2 * SR); hm = min(int(0.08 * SR), n - h0)
                if hm > 0: per[h0:h0 + hm] += hat(hm, rng)
        pos += compas; c += 1
    mus = reverb(lowpass(mus, 0.12 if est.get("vinilo") else 0.18)) + per
    if est.get("vinilo"):  # crujido de disco
        mus += (rng.random(len(mus)) > 0.9993) * rng.standard_normal(len(mus)) * 0.25
    mus = mus[: int(segundos * SR)]
    t = np.arange(len(mus)) / SR
    mus *= np.minimum(1, t / 1.5) * np.minimum(1, (segundos - t) / 2.0)
    mus = mus / (np.abs(mus).max() + 1e-9) * 0.8
    izq = mus; der = np.roll(mus, int(0.012 * SR))
    est = (np.stack([izq, der], 1) * 32767).astype(np.int16)
    with wave.open(salida, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(est.tobytes())
    print(f"[musica] {animo} {segundos:.1f}s -> {salida}")


if __name__ == "__main__":
    a = sys.argv[1:]
    if len(a) < 3:
        print(__doc__); sys.exit(1)
    sem = int(a[a.index("--semilla") + 1]) if "--semilla" in a else 1
    generar(a[0], float(a[1]), a[2], sem)
