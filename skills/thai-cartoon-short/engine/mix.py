"""mix.py v3 — realistic scene-bed mix + Thai BGM & v3 SFX stems.
usage: python3 mix.py voice.wav <episode_dir> -> assets/master.wav (-14 LUFS / -1 dBTP)
"""
import json, sys, os, subprocess, wave, numpy as np
from scipy.signal import butter, sosfilt
SR = 44100
def rd(p):
    w = wave.open(p); n = w.getnframes(); ch = w.getnchannels(); sr = w.getframerate()
    x = np.frombuffer(w.readframes(n), np.int16).astype(np.float32).reshape(-1, ch).mean(1) / 32768
    if sr != SR:
        import scipy.signal as ss; x = ss.resample_poly(x, SR, sr)
    return x
def wr(p, x):
    x = np.clip(x, -1, 1); w = wave.open(p, "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x * 32767).astype(np.int16).tobytes()); w.close()

CAP = json.load(open("captions.json", encoding="utf-8")); L = {l["i"]: l["start"] for l in CAP["lines"]}
EP = sys.argv[2]
voice_p = sys.argv[1]
vox = rd(voice_p) if os.path.exists(voice_p) else None
TOTAL = float(os.environ.get("TOTAL", CAP["duration"] + 1.2))
if vox is not None: TOTAL = max(TOTAL, len(vox) / SR + 1.2)
N = int(TOTAL * SR); F = "assets/foley/"
ALL_STEMS = "murmur fan wind steps chime coin paper stamp pad water boom thai_bgm shop_bell whoosh drawer meow".split()
G = {k: rd(F + k + ".wav") for k in ALL_STEMS if os.path.exists(F + k + ".wav")}
SH = {s[0]: s[1] for s in json.load(open("shots.json"))}
ST = [L[i] for i in range(len(L))]; EN = ST[1:] + [TOTAL]
ns = {}; exec(open(os.path.join(EP, "cues.py"), encoding="utf-8").read().split("# CUES")[0], ns); BED = ns["BED"]
bed = np.zeros(N, np.float32); XF = int(.6 * SR)
for s, (a, b) in enumerate(zip(ST, EN)):
    i0, i1 = int(a * SR), min(N, int(b * SR)); seg = np.zeros(N, np.float32)
    lo, hi = max(0, i0 - XF), min(N, i1 + XF)
    for stem, g in BED[s % len(BED)].items():
        if stem not in G: continue
        x = G[stem]; m = hi - lo; seg[lo:hi] += g * np.tile(x, m // len(x) + 2)[:m]
    ramp = np.zeros(N, np.float32); r = np.ones(hi - lo, np.float32)
    n = min(XF, hi - lo); r[:n] = np.linspace(0, 1, n); r[-n:] = np.minimum(r[-n:], np.linspace(1, 0, n)); ramp[lo:hi] = r
    bed += seg * ramp
def hit(name, t, g=.7):
    if name not in G: return
    x = G[name]; i = int(t * SR)
    if 0 <= i < N: m = min(len(x), N - i); bed[i:i + m] += g * x[:m]
exec(open(os.path.join(EP, "cues.py"), encoding="utf-8").read().split("# CUES")[1])
# duck bed under voice
if vox is not None:
    v = np.zeros(N, np.float32); v[:min(N, len(vox))] = np.abs(vox[:N])
    e = sosfilt(butter(2, 6, "low", fs=SR, output="sos"), v); e = np.clip(e / (np.percentile(e, 95) + 1e-6), 0, 1)
    bed *= (1 - .55 * e); mix = bed * .8; mix[:min(N, len(vox))] += vox[:N] * 1.0
else: mix = bed * .8
mix = np.clip(mix, -2, 2); wr("assets/_pre.wav", mix / max(1, np.abs(mix).max()))
cmd = ["ffmpeg", "-y", "-loglevel", "error", "-i", "assets/_pre.wav", "-af", "acompressor=threshold=0.25:ratio=3:attack=5:release=80,loudnorm=I=-14:TP=-1.2:LRA=7", "-ar", "48000", "assets/master.wav"]
subprocess.run(cmd, check=True)
out = subprocess.run(["ffmpeg", "-i", "assets/master.wav", "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
print([l for l in out.splitlines() if "I:" in l or "Peak:" in l][-2:], "total", round(TOTAL, 1))
