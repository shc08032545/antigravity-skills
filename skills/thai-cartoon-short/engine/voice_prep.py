#!/usr/bin/env python3
"""voice_prep.py — raw TTS WAV (AI Studio / Gemini Puck etc.) -> broadcast-ready narration.

    python3 voice_prep.py raw.wav assets/voice_proc.wav [--tempo 1.0] [--no-trim]

Chain: trim leading/trailing silence -> atempo (pace) -> 70 Hz high-pass -> +2.5 dB presence at 3.2 kHz
-> gentle 2.5:1 compressor -> limiter at -0.45 dBFS -> 48 kHz mono.  Prints the final duration, which is
the number every later step needs (captions, scene plan, TOTAL = voice + ~1.2 s tail).
"""
import argparse, subprocess

ap = argparse.ArgumentParser()
ap.add_argument("src"); ap.add_argument("dst")
ap.add_argument("--tempo", type=float, default=1.0, help="1.0 = original pace; v11 locked standard = 1.0 (no rubberband); v9 used 1.08-1.12")
ap.add_argument("--no-trim", action="store_true")
A = ap.parse_args()

trim = "" if A.no_trim else ("silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.05,areverse,"
                             "silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.25,areverse,")
chain = (f"{trim}atempo={A.tempo},highpass=f=70,equalizer=f=3200:t=q:w=1.2:g=2.5,"
         "acompressor=threshold=0.12:ratio=2.5:attack=8:release=120:makeup=1.6,alimiter=limit=0.95")
subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", A.src, "-af", chain, "-ar", "48000", "-ac", "1", A.dst], check=True)
d = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", A.dst],
                         capture_output=True, text=True).stdout)
print(f"{A.dst}: {d:.3f} s  ->  suggested TOTAL = {d + 1.2:.1f} s")
