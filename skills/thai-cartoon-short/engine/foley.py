"""foley.py v3 — numpy-synth ambience/SFX + Signature Vintage Thai Pentatonic BGM + shopkeeper SFX.
usage: python3 foley.py <outdir>  -> 44.1k mono wavs
"""
import numpy as np, sys, os, wave
from scipy.signal import butter, sosfilt
SR = 44100; rng = np.random.default_rng(7)
def bp(x, lo, hi, o=2): return sosfilt(butter(o, [lo, hi], "band", fs=SR, output="sos"), x)
def lp(x, f, o=2): return sosfilt(butter(o, f, "low", fs=SR, output="sos"), x)
def hp(x, f, o=2): return sosfilt(butter(o, f, "high", fs=SR, output="sos"), x)
def noise(n): return rng.standard_normal(n)
def pink(n):
    f = np.fft.rfft(noise(n)); k = np.arange(len(f)); k[0] = 1; return np.fft.irfft(f / np.sqrt(k), n)
def norm(x, pk=.9): return x / (np.abs(x).max() + 1e-9) * pk
def env(n, a, d): e = np.ones(n); na, nd = int(a * SR), int(d * SR); e[:na] = np.linspace(0, 1, max(na, 1)); e[-nd:] = np.linspace(1, 0, max(nd, 1)); return e
def save(p, x):
    x = np.clip(x, -1, 1); w = wave.open(p, "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x * 32767).astype(np.int16).tobytes()); w.close()
def click(n, f=1800, dec=.02, g=1):
    t = np.arange(n) / SR; return g * np.sin(2 * np.pi * f * t) * np.exp(-t / dec) * (1 + .3 * noise(n))

def rail_clatter(dur=20, spd=1.0):
    n = int(dur * SR); y = np.zeros(n); per = .62 / spd; t = .1
    while t < dur - .5:
        for k, off in enumerate((0, .11)):
            i = int((t + off) * SR + rng.integers(-300, 300)); m = int(.12 * SR)
            c = click(m, 1500 + 400 * k + rng.integers(-150, 150), .016, .8 - .2 * k) + .6 * click(m, 90, .06, 1)
            y[i:i + m] += c[:max(0, min(m, n - i))]
        t += per * (1 + .03 * rng.standard_normal())
    rumble = lp(pink(n), 180) * 1.6
    return norm(y + rumble * .6 + bp(pink(n), 400, 2500) * .05, .8)

def diesel_idle(dur=20):
    n = int(dur * SR); t = np.arange(n) / SR; base = 38 + 1.2 * np.sin(2 * np.pi * .3 * t)
    ph = 2 * np.pi * np.cumsum(base) / SR
    y = np.sin(ph) + .6 * np.sin(2 * ph) + .45 * np.sin(3 * ph) + .25 * np.sin(4 * ph)
    y *= (1 + .35 * np.sin(2 * np.pi * 9.5 * t + 1.2 * noise(n).cumsum() / 300))
    return norm(lp(y, 600) + lp(pink(n), 250) * .5, .7)

def murmur(dur=20, lo=300, hi=2500):
    n = int(dur * SR); y = bp(pink(n), lo, hi) * (1 + .6 * lp(pink(n), 3)); return norm(y, .6)
def fan(dur=20):
    n = int(dur * SR); t = np.arange(n) / SR; return norm(bp(pink(n), 200, 900) * (1 + .4 * np.sin(2 * np.pi * 5.2 * t)) + .3 * lp(pink(n), 120), .5)
def wind_birds(dur=20):
    n = int(dur * SR); w = lp(pink(n), 700) * .8; y = w.copy()
    for _ in range(int(dur / 2.5)):
        s = rng.uniform(0, dur - .6); L = int(.18 * SR); tt = np.arange(L) / SR
        f = 3200 + 900 * np.sin(2 * np.pi * (14 + rng.uniform(0, 8)) * tt)
        c = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt / .06) * .12
        i = int(s * SR); y[i:i + L] += c[:max(0, min(L, n - i))]
    return norm(y, .5)
def footsteps(dur=20, rate=1.7):
    n = int(dur * SR); y = np.zeros(n); t = .3
    while t < dur - .3:
        m = int(.09 * SR); y[int(t * SR):int(t * SR) + m] += lp(noise(m), 900) * np.exp(-np.arange(m) / SR / .025) * rng.uniform(.5, 1)
        t += 1 / rate * rng.uniform(.85, 1.15)
    return norm(y, .6)
def chime():
    out = []
    for f, d in ((784, .5), (622, 1.0)):
        t = np.arange(int(d * SR)) / SR; out.append(np.sin(2 * np.pi * f * t) * np.exp(-t / .35) + .3 * np.sin(2 * np.pi * 2 * f * t) * np.exp(-t / .2))
    return norm(np.concatenate(out), .6)
def horn(dur=1.6):
    n = int(dur * SR); t = np.arange(n) / SR; y = sum(np.sin(2 * np.pi * f * t) for f in (311, 370, 466)); return norm(lp(y, 1500) * env(n, .08, .4), .6)
def coin_clink():
    y = np.zeros(int(.9 * SR))
    for s, f in ((0, 3400), (.11, 4200), (.2, 3700)):
        i = int(s * SR); m = int(.3 * SR); t = np.arange(m) / SR; y[i:i + m] += (np.sin(2 * np.pi * f * t) + .5 * np.sin(2 * np.pi * f * 2.76 * t)) * np.exp(-t / .07) * .5
    return norm(y, .7)
def paper_whoosh():
    n = int(.5 * SR); return norm(bp(noise(n), 1500, 6000) * np.hanning(n), .6)
def stamp():
    n = int(.6 * SR); t = np.arange(n) / SR; return norm(np.sin(2 * np.pi * 70 * t) * np.exp(-t / .12) + .5 * lp(noise(n), 1200) * np.exp(-t / .03), .9)
def boom(dur=2.6):
    n = int(dur * SR); t = np.arange(n) / SR
    low = np.sin(2 * np.pi * np.cumsum(38 + 45 * np.exp(-t / .12)) / SR) * np.exp(-t / .55)
    return norm(low + lp(noise(n), 500) * np.exp(-t / .25) * .8 + lp(pink(n), 160) * np.exp(-t / .9) * .5, .95)
def water_lap(dur=20):
    n = int(dur * SR); t = np.arange(n) / SR
    return norm(bp(pink(n), 150, 1200) * (.55 + .45 * np.sin(2 * np.pi * .23 * t + 1.1 * lp(noise(n), 1).cumsum() / 4000)) + lp(pink(n), 90) * .6, .5)
def pad(dur=20):
    n = int(dur * SR); t = np.arange(n) / SR; y = sum(np.sin(2 * np.pi * f * t + p) * a for f, a, p in ((130.8, 1, 0), (196, .7, 1), (261.6, .5, 2), (329.6, .3, 3)))
    return norm(y * (.85 + .15 * np.sin(2 * np.pi * .12 * t)), .5)

# ---- v3 NEW: Signature Vintage Thai Pentatonic Acoustic/Khim BGM + Shopkeeper SFX ----
def _pluck(freq, dur=0.7, bright=0.35):
    """Warm plucked acoustic/khim-like note with gentle wooden resonance."""
    n = int(dur * SR); t = np.arange(n) / SR
    y = (np.sin(2 * np.pi * freq * t) * np.exp(-t / .28)
         + bright * np.sin(2 * np.pi * 2 * freq * t) * np.exp(-t / .16)
         + 0.14 * np.sin(2 * np.pi * 3 * freq * t) * np.exp(-t / .09))
    attack = np.minimum(1.0, t / 0.008)
    return y * attack

def thai_bgm(dur=24.0):
    """Signature warm vintage Thai C-pentatonic storybook BGM loop (96 BPM, soft khim/guitar + bass)."""
    n = int(dur * SR); y = np.zeros(n, np.float32)
    step = 60.0 / 96.0 / 2.0  # eighth note = 0.3125s
    # Warm Thai pentatonic melody motif (C4, D4, E4, G4, A4, C5, D5)
    mel = [261.63, 329.63, 392.00, 440.00, 392.00, 329.63, 293.66, 329.63,
           261.63, 392.00, 523.25, 440.00, 392.00, 329.63, 293.66, 0.0]
    bass = [130.81, 0, 0, 0, 196.00, 0, 0, 0, 110.00, 0, 0, 0, 146.83, 0, 196.00, 0]
    idx = 0; t = 0.0
    while t < dur - 0.4:
        f = mel[idx % len(mel)]
        if f > 0:
            p = _pluck(f, 0.65, 0.32) * 0.42
            i = int(t * SR); m = min(len(p), n - i); y[i:i + m] += p[:m]
        bf = bass[idx % len(bass)]
        if bf > 0:
            bp_note = _pluck(bf, 0.95, 0.12) * 0.55
            i = int(t * SR); m = min(len(bp_note), n - i); y[i:i + m] += bp_note[:m]
        idx += 1; t += step
    # Warm lowpass & gentle fade at loop edges so tiling is seamless
    y = lp(y, 2600) * env(n, 0.15, 0.25)
    return norm(y, 0.55)

def shop_bell():
    """Bright vintage wooden shop door brass bell (กระดิ่งหน้าร้านชำ)."""
    n = int(1.3 * SR); y = np.zeros(n)
    for start, amp in ((0.0, 1.0), (0.14, 0.72), (0.29, 0.45)):
        i = int(start * SR); m = min(int(0.85 * SR), n - i); t = np.arange(m) / SR
        bell = (np.sin(2 * np.pi * 2480 * t) * np.exp(-t / 0.28)
                + 0.55 * np.sin(2 * np.pi * 4970 * t) * np.exp(-t / 0.16)
                + 0.25 * np.sin(2 * np.pi * 7420 * t) * np.exp(-t / 0.09))
        y[i:i + m] += amp * bell * np.minimum(1.0, t / 0.004)
    return norm(y, 0.78)

def whoosh():
    """Soft whip-pan / scene transition air whoosh."""
    n = int(0.38 * SR); t = np.arange(n) / SR
    w = bp(pink(n), 350, 2600) * np.sin(np.pi * t / 0.38) ** 2
    return norm(w, 0.65)

def drawer():
    """Wooden cash drawer slide + soft clunk."""
    n = int(0.55 * SR); t = np.arange(n) / SR
    slide = bp(pink(n), 180, 1100) * np.exp(-((t - 0.18) / 0.12) ** 2)
    clunk = np.sin(2 * np.pi * 115 * np.maximum(0, t - 0.34)) * np.exp(-np.maximum(0, t - 0.34) / 0.04) * (t >= 0.34)
    return norm(slide * 0.7 + clunk * 0.9, 0.80)

def meow():
    """Cute soft ginger cat 'mrr-ow' chirp for เจ้าส้ม."""
    n = int(0.52 * SR); t = np.arange(n) / SR
    f = 620 + 280 * np.sin(np.pi * (t / 0.52) ** 0.85) - 180 * (t / 0.52)
    ph = 2 * np.pi * np.cumsum(f) / SR
    y = (np.sin(ph) + 0.45 * np.sin(2 * ph) + 0.18 * np.sin(3 * ph)) * np.sin(np.pi * t / 0.52) ** 1.4
    return norm(lp(y, 2400), 0.62)

if __name__ == "__main__":
    o = sys.argv[1]; os.makedirs(o, exist_ok=True)
    stems = (
        ("clatter", rail_clatter(24)), ("diesel", diesel_idle(24)), ("murmur", murmur(24)),
        ("fan", fan(24)), ("wind", wind_birds(24)), ("steps", footsteps(24)),
        ("chime", chime()), ("horn", horn()), ("coin", coin_clink()),
        ("paper", paper_whoosh()), ("stamp", stamp()), ("pad", pad(24)),
        ("water", water_lap(24)), ("boom", boom()),
        # v3 new stems
        ("thai_bgm", thai_bgm(24)), ("shop_bell", shop_bell()),
        ("whoosh", whoosh()), ("drawer", drawer()), ("meow", meow()),
    )
    for nm, x in stems:
        save(f"{o}/{nm}.wav", x)
    print("ok", os.listdir(o))
