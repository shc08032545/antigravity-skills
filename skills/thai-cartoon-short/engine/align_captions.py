#!/usr/bin/env python3
"""align_captions.py — TTS script + voice WAV -> captions.json (lines -> phrases with start/end seconds).

    python3 align_captions.py --tts tts.txt --wav assets/voice_proc.wav [--repl repl.json] [--out captions.json]
                              [--engine auto|whisper|silence]

Engines (auto tries them in this order):
  whisper  word timestamps from --words file, faster-whisper (python) or `npx hyperframes transcribe`; the TTS text is
           matched character-by-character to the transcript, so captions always show YOUR script text.
  silence  no ASR available (offline / blocked model download): ffmpeg silencedetect + line-level DP —
           every line gets a span whose speech rate is closest to the global rate, line breaks prefer
           long pauses; phrases are placed by characters on speech time and snapped to nearby pauses.
           Accurate to ~0.1-0.3 s on Gemini/AI Studio TTS, which pauses at every space in the script.

tts.txt: one spoken line per row, phrases separated by single spaces (the TTS pauses there).
repl.json: [["สองพันห้าร้อยหกสิบเก้า","2569"], ...] — spoken words -> on-screen text (numbers as digits).
Lines whose speech rate is far from the film's average are flagged "CHECK" — look at those in the snapshot.
"""
import argparse, difflib, json, math, os, re, subprocess, sys

ap = argparse.ArgumentParser()
ap.add_argument("--tts", required=True); ap.add_argument("--wav", required=True)
ap.add_argument("--repl"); ap.add_argument("--out", default="captions.json")
ap.add_argument("--engine", default="auto", choices=["auto", "whisper", "silence"])
ap.add_argument("--noise", default="-38dB"); ap.add_argument("--min-sil", type=float, default=0.18)
ap.add_argument("--words", help="word-timestamp JSON from any ASR: [{text,start,end}] (skips running ASR here)")
ap.add_argument("--lang", default="th"); ap.add_argument("--model", default="small")
A = ap.parse_args()

REPL = json.load(open(A.repl, encoding="utf-8")) if A.repl else []
def disp(s):
    for k, v in REPL:
        s = s.replace(k, " " + v)
    return " ".join(s.split())

dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", A.wav],
                           capture_output=True, text=True).stdout.strip())
lines = [l.strip() for l in open(A.tts, encoding="utf-8") if l.strip()]
L = len(lines)
nchar = [len(l.replace(" ", "")) for l in lines]


def whisper_words():
    """[(text, start, end)] or None."""
    if A.words:
        d = json.load(open(A.words, encoding="utf-8")); d = d.get("words", d) if isinstance(d, dict) else d
        return [(w.get("text", w.get("word", "")).strip(), float(w["start"]), float(w["end"])) for w in d]
    try:
        from faster_whisper import WhisperModel
        m = WhisperModel(A.model, compute_type="int8")
        segs, _ = m.transcribe(A.wav, language=A.lang, word_timestamps=True)
        ws = [(w.word.strip(), w.start, w.end) for s in segs for w in (s.words or [])]
        if ws: return ws
    except Exception as e:
        print(f"[whisper] faster-whisper unavailable: {type(e).__name__}", file=sys.stderr)
    try:
        r = subprocess.run(["npx", "hyperframes", "transcribe", A.wav, "--model", A.model, "--language", A.lang, "--json"],
                           capture_output=True, text=True, timeout=900)
        m = re.search(r"\{.*\}|\[.*\]", r.stdout, re.S)
        if r.returncode == 0 and m:
            d = json.loads(m.group(0))
            words = d.get("words", d) if isinstance(d, dict) else d
            ws = [(w.get("text", w.get("word", "")).strip(), float(w["start"]), float(w["end"])) for w in words]
            if ws: return ws
        print(f"[whisper] hyperframes transcribe failed (exit {r.returncode})", file=sys.stderr)
    except Exception as e:
        print(f"[whisper] hyperframes transcribe unavailable: {type(e).__name__}", file=sys.stderr)
    return None


def align_whisper(ws):
    hyp, ht = "", []
    for w, s, e in ws:
        w = w.replace(" ", "")
        for k, ch in enumerate(w):
            hyp += ch; ht.append(s + (e - s) * (k + 0.5) / max(1, len(w)))
    ref = "".join(l.replace(" ", "") for l in lines)
    sm = difflib.SequenceMatcher(None, ref, hyp, autojunk=False)
    rt = [None] * len(ref)
    for a, b, n in sm.get_matching_blocks():
        for k in range(n): rt[a + k] = ht[b + k]
    # interpolate unmatched characters
    known = [i for i, t in enumerate(rt) if t is not None]
    if len(known) < len(ref) * 0.5:
        return None, sm.ratio()
    for i in range(len(rt)):
        if rt[i] is None:
            lo = max([k for k in known if k < i], default=None); hi = min([k for k in known if k > i], default=None)
            rt[i] = rt[hi] if lo is None else rt[lo] if hi is None else rt[lo] + (rt[hi] - rt[lo]) * (i - lo) / (hi - lo)
    out, pos = [], 0
    for i, l in enumerate(lines):
        ph = []
        for w in l.split(" "):
            n = len(w); s = rt[pos] - 0.08; e = rt[pos + n - 1] + 0.12; pos += n
            ph.append(dict(t=disp(w), s=round(max(0, s), 3), e=round(min(dur, e), 3)))
        for k in range(len(ph) - 1):  # no overlaps
            if ph[k]["e"] > ph[k + 1]["s"]: ph[k]["e"] = ph[k + 1]["s"]
        S = max(0.1, ph[-1]["e"] - ph[0]["s"])
        out.append(dict(i=i, start=ph[0]["s"], end=ph[-1]["e"], tts=l, text=disp(l), phrases=ph, rate=round(nchar[i] / S, 1)))
    return out, sm.ratio()


def align_silence():
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", A.wav, "-af", f"silencedetect=noise={A.noise}:d={A.min_sil}", "-f", "null", "-"],
                       capture_output=True, text=True)
    vals = [float(x) for x in re.findall(r"silence_(?:start|end): ([0-9.]+)", r.stderr)]
    if len(vals) % 2: vals.append(dur)
    pauses = [(a, b) for a, b in zip(vals[0::2], vals[1::2]) if a > 0.05 and b < dur - 0.05]
    speech_start = vals[1] if vals and vals[0] < 0.05 else 0.0
    speech_end = vals[-2] if vals and vals[-1] >= dur - 0.05 else dur

    def speech_between(t0, t1):
        d = t1 - t0
        for a, b in pauses:
            lo, hi = max(a, t0), min(b, t1)
            if hi > lo: d -= hi - lo
        return max(d, 1e-3)

    r0 = sum(nchar) / speech_between(speech_start, speech_end)
    # candidate boundaries: (time_end_prev, time_start_next, penalty)
    cands = [(speech_start, speech_start, 0.0)]
    for a, b in pauses:
        cands.append((a, b, 0.0))
    t = speech_start
    while t < speech_end:
        if all(not (a - 0.05 <= t <= b + 0.05) for a, b in pauses):
            cands.append((t, t, 0.35))
        t += 0.1
    cands.append((speech_end, speech_end, 0.0))
    cands.sort()
    K = len(cands)
    long_p = [(a, b) for a, b in pauses if b - a >= 0.45]

    def line_cost(i, ja, jb):
        t0 = cands[ja][1]; t1 = cands[jb][0]
        if t1 - t0 < 0.4:
            return 1e9
        r = nchar[i] / speech_between(t0, t1)
        c = (math.log(r / r0)) ** 2 * 8.0
        c += 0.6 * sum(1 for a, b in long_p if a > t0 + 0.05 and b < t1 - 0.05)
        return c

    INF = 1e18
    dp = [[INF] * K for _ in range(L + 1)]
    bt = [[-1] * K for _ in range(L + 1)]
    dp[0][0] = 0.0
    for i in range(L):
        for ja in range(K):
            if dp[i][ja] >= INF:
                continue
            for jb in range(ja + 1, K):
                if cands[jb][1] - cands[ja][1] > 14:
                    break
                if i == L - 1 and jb != K - 1:
                    continue
                c = dp[i][ja] + line_cost(i, ja, jb) + cands[jb][2]
                if c < dp[i + 1][jb]:
                    dp[i + 1][jb] = c; bt[i + 1][jb] = ja
    js = [K - 1]
    for i in range(L, 0, -1):
        js.append(bt[i][js[-1]])
    js = js[::-1]

    out = []
    for i in range(L):
        t0, t1 = cands[js[i]][1], cands[js[i + 1]][0]
        words = lines[i].split(" ")
        inner = [(a, b) for a, b in pauses if a > t0 + 0.05 and b < t1 - 0.05]
        S = speech_between(t0, t1)
        tot = sum(len(w) for w in words)
        def st_to_t(st):
            acc, cur = 0.0, t0
            for a, b in inner + [(t1, t1)]:
                d = a - cur
                if st <= acc + d:
                    return cur + (st - acc)
                acc += d; cur = b
            return t1
        bounds = []
        acc = 0
        used = set()
        for w in words[:-1]:
            acc += len(w)
            tt = st_to_t(acc / tot * S)
            best = None
            for k, (a, b) in enumerate(inner):
                if k not in used and abs((a + b) / 2 - tt) < 0.6 and (best is None or abs((a + b) / 2 - tt) < abs(sum(inner[best]) / 2 - tt)):
                    best = k
            if best is not None:
                used.add(best); bounds.append(inner[best])
            else:
                bounds.append((tt, tt))
        ph = []
        s = t0
        for k, w in enumerate(words):
            e = bounds[k][0] if k < len(bounds) else t1
            ph.append(dict(t=disp(w), s=round(s, 3), e=round(e, 3)))
            if k < len(bounds):
                s = bounds[k][1]
        out.append(dict(i=i, start=round(t0, 3), end=round(t1, 3), tts=lines[i], text=disp(lines[i]), phrases=ph,
                        rate=round(nchar[i] / S, 1)))

    return out, r0


engine, out, info = None, None, ""
if A.engine in ("auto", "whisper"):
    ws = whisper_words()
    if ws:
        out, ratio = align_whisper(ws)
        if out: engine, info = "whisper", f"text match {ratio:.0%}"
        else: print(f"[whisper] transcript matched only {ratio:.0%} of the script — falling back", file=sys.stderr)
    if not out and A.engine == "whisper":
        sys.exit("whisper engine failed")
if not out:
    out, r0 = align_silence(); engine, info = "silence", f"global rate {r0:.1f} c/s"

rates = [o["rate"] for o in out]; rm = sorted(rates)[len(rates) // 2]
json.dump(dict(duration=dur, engine=engine, lines=out), open(A.out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(f"engine: {engine} ({info}) · {L} lines · {dur:.2f}s -> {A.out}")
for o in out:
    flag = "  CHECK" if abs(math.log(max(o["rate"], .1) / rm)) > 0.45 else ""
    print(f"{o['i']:2d} {o['start']:6.2f}-{o['end']:6.2f} {o['rate']:5.1f}  {o['text']}{flag}")
