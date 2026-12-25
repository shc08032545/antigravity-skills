#!/usr/bin/env python3
"""align_stable.py — Word-level Thai forced alignment using jianfch/stable-ts (stable_whisper).
Aligns tts.txt directly to voice.wav and outputs exact captions.json compatible with thai-cartoon-short.
Usage: python3 align_stable.py --tts tts.txt --wav assets/voice_proc.wav --out captions.json [--model small]
"""
import argparse, json, subprocess, sys
import stable_whisper


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tts", required=True)
    ap.add_argument("--wav", required=True)
    ap.add_argument("--out", default="captions.json")
    ap.add_argument("--model", default="small")
    ap.add_argument("--lang", default="th")
    a = ap.parse_args()

    dur = float(
        subprocess.run(
            ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", a.wav],
            capture_output=True, text=True, check=True,
        ).stdout.strip()
    )
    lines = [l.strip() for l in open(a.tts, encoding="utf-8") if l.strip()]
    full_text = "\n".join(lines)

    model = stable_whisper.load_faster_whisper(a.model, device="cpu", compute_type="int8")
    result = model.align(a.wav, full_text, language=a.lang, original_split=True)

    cap_lines = []
    segs = result.segments
    for i, text in enumerate(lines):
        if i < len(segs):
            seg = segs[i]
            s, e = round(max(0.0, float(seg.start)), 3), round(min(dur, float(seg.end)), 3)
        else:
            s = cap_lines[-1]["end"] if cap_lines else 0.0
            e = round(dur, 3)
        span = max(0.1, e - s)
        parts = [p for p in text.split(" ") if p]
        nch = sum(len(p) for p in parts) or 1
        phrases = []
        acc = s
        for p in parts:
            pd = span * (len(p) / nch)
            phrases.append({"t": p, "s": round(acc, 3), "e": round(acc + pd, 3)})
            acc += pd
        cap_lines.append({
            "i": i,
            "start": s,
            "end": e,
            "tts": text,
            "text": text,
            "phrases": phrases,
            "rate": round(len(text.replace(" ", "")) / span, 1),
        })

    out = {"duration": round(dur, 6), "engine": f"stable-ts:{a.model}", "lines": cap_lines}
    with open(a.out, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=1)
    print(f"[stable-ts] aligned {len(cap_lines)} lines ({dur:.2f}s) -> {a.out}")


if __name__ == "__main__":
    main()
