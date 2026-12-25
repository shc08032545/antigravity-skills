#!/usr/bin/env python3
"""ใช้: python build.py <episode_dir> <voice.wav> <work_dir> [--new-captions]   (Windows / macOS / Linux)"""
import os, pathlib, shutil, subprocess, sys

if len(sys.argv) < 4:
    sys.exit(__doc__)
S = pathlib.Path(__file__).resolve().parent
E = S / "engine"
EP, VOICE, W = (pathlib.Path(a).resolve() for a in sys.argv[1:4])
missing = [t for t in ("ffmpeg", "ffprobe", "node", "npm") if not shutil.which(t)]
if missing:
    sys.exit("ไม่พบโปรแกรม: " + ", ".join(missing))
for d in ("assets", "out", "qa"):
    (W / d).mkdir(parents=True, exist_ok=True)
os.chdir(W)
env = dict(os.environ, PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1",
           PYTHONPATH=os.pathsep.join([str(E), str(EP)]), NODE_PATH=str(W / "node_modules"))

def run(*cmd, **extra):
    subprocess.run([str(c) for c in cmd], check=True, env=dict(env, **extra))

def py(script, *args, **extra):
    run(sys.executable, script, *args, **extra)

def ff(*args):
    run("ffmpeg", "-y", "-loglevel", "error", *args)

if not (W / "node_modules" / "puppeteer-core").is_dir():
    run(shutil.which("npm"), "install", "--silent", "puppeteer-core")
py(E / "voice_prep.py", VOICE, "assets/voice_proc.wav")
if "--new-captions" in sys.argv or not (EP / "captions.json").exists():
    py(E / "align_captions.py", "--tts", EP / "tts.txt", "--wav", "assets/voice_proc.wav",
       "--engine", "silence", "--out", EP / "captions.json")
shutil.copy(EP / "captions.json", "captions.json")
py(EP / "art_ep.py")
for mode in ("shots", "stills", "render"):
    py(E / "compositor.py", EP, mode)
total = subprocess.run([sys.executable, "-c", "import shots; print(shots.TOTAL)"], env=env,
                       capture_output=True, text=True, check=True).stdout.strip()
py(E / "foley.py", "assets/foley")
py(E / "mix.py", "assets/voice_proc.wav", EP, TOTAL=total)
ff("-i", "assets/master.wav", "-af", "volume=2.2dB,alimiter=limit=0.78:attack=3:release=40:level=disabled",
   "-ar", "48000", "assets/master_f.wav")
ff("-ss", "2.6", "-i", "out/video.mp4", "-frames:v", "1", "-q:v", "2", "out/cover.jpg")
ff("-i", "out/video.mp4", "-i", "assets/master_f.wav", "-i", "out/cover.jpg", "-map", "0:v", "-map", "1:a", "-map", "2:v",
   "-c:v:0", "copy", "-c:v:1", "mjpeg", "-c:a", "aac", "-b:a", "192k", "-disposition:v:1", "attached_pic",
   "-t", total, "out/final.mp4")
py(E / "qa_gate.py", "post", "--mp4", "out/final.mp4", "--total", total, "--max-mb", "30")
