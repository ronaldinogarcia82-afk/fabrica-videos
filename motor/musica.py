#!/usr/bin/env python3
"""Música de fondo generada con código (sin derechos de autor). Cada video sale distinto (semilla).

Ánimos: motivacional | epico | misterio | alegre | triste | tension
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


def generar(animo, segundos, salida, semilla=1):
    tonica, bpm, prog, conBombo, conHat, conArp = ANIMOS.get(animo, ANIMOS["motivacional"])
    rng = np.random.default_rng(semilla)
    beat = 60 / bpm
    compas = int(4 * beat * SR)
    n = int((segundos + 1) * SR)
    mus = np.zeros(n); per = np.zeros(n)
    base = NOTAS[tonica] - 9 - 12  # relativo a A4, una octava abajo
    c = 0; pos = 0
    while pos < n:
        grado, tipo = prog[c % len(prog)]
        notas = acorde(base + grado, tipo)
        L = min(compas, n - pos)
        mus[pos:pos + L] += pad([hz(x) for x in notas], L, rng)[:L] * 0.9
        mus[pos:pos + L] += np.sin(2 * np.pi * hz(base + grado - 12) * np.arange(L) / SR) * 0.18  # bajo
        if conArp:
            paso = int(beat / 2 * SR)
            patron = rng.permutation([0, 1, 2, 1, 2, 0, 2, 1])
            for k in range(8):
                p0 = pos + k * paso
                if p0 >= n: break
                m = min(int(0.6 * SR), n - p0)
                f = hz(notas[patron[k] % 3] + 12)
                mus[p0:p0 + m] += pluck(f, m) * 0.16
        for k in range(4):
            p0 = pos + int(k * beat * SR)
            if p0 >= n: break
            m = min(int(0.4 * SR), n - p0)
            if conBombo and c > 0: per[p0:p0 + m] += bombo(m) * 0.5
            if conHat:
                h0 = p0 + int(beat / 2 * SR); hm = min(int(0.08 * SR), n - h0)
                if hm > 0: per[h0:h0 + hm] += hat(hm, rng)
        pos += compas; c += 1
    mus = reverb(lowpass(mus, 0.18)) + per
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
