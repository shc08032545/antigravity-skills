#!/usr/bin/env python3
"""lipsync_rhubarb.py — Generate 2D phoneme mouth-shape timeline (A-H, X) from WAV using Rhubarb Lip Sync.
Usage: python3 lipsync_rhubarb.py voice.wav out_lipsync.json
"""
import json, shutil, subprocess, sys

if len(sys.argv) < 3:
    sys.exit(__doc__)

rhubarb = shutil.which("rhubarb") or "/home/antigravity/.local/bin/rhubarb"
wav_in, json_out = sys.argv[1], sys.argv[2]
subprocess.run([rhubarb, "-f", "json", "-r", "phonetic", "-o", json_out, wav_in], check=True)
data = json.loads(open(json_out, encoding="utf-8").read())
cues = data.get("mouthCues", [])
print(f"[rhubarb] {len(cues)} mouth cues (dur={data.get('metadata',{}).get('duration',0):.2f}s) -> {json_out}")
