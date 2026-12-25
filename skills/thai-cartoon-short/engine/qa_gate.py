#!/usr/bin/env python3
"""qa_gate.py — one gate before and after render. Exit 0 = pass, 1 = fail.

  pre : python3 qa_gate.py pre  --site site [--layout ../kit/layout_check.mjs]
  post: python3 qa_gate.py post --mp4 out/name.mp4 --total 90.4 [--max-mb 45] [--sheet out/sheet.jpg]

pre  = hyperframes lint (0 errors, 0 warnings) + no repeat:-1 + karaoke page <= 34 chars
       + layout_check.mjs (0 errors) + hyperframes check summary (reported, not failing)
post = duration +-0.15 s, full decode with 0 errors, loudness -15..-13 LUFS, true peak <= -0.5 dBTP,
       attached_pic present, size limit, 4x3 contact sheet for a visual look.
"""
import argparse, glob, json, os, re, subprocess, sys

def run(cmd, cwd=None, timeout=600):
    p = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, timeout=timeout)
    return p.returncode, p.stdout, p.stderr

results = []
def check(name, ok, detail="", fatal=True):
    results.append((name, ok, detail, fatal))
    mark = "PASS" if ok else ("FAIL" if fatal else "WARN")
    print(f"[{mark}] {name}" + (f" — {detail}" if detail else ""))

def pre(a):
    site = os.path.abspath(a.site)
    rc, out, err = run(["npx", "hyperframes", "lint", "--json"], cwd=site)
    try:
        j = json.loads(out[out.index("{"):])
        ne, nw = j.get("errorCount", len(j.get("errors", []))), j.get("warningCount", len(j.get("warnings", [])))
    except Exception:
        ne = len(re.findall(r"error", out + err, re.I)); nw = -1
    check("lint errors = 0", ne == 0, f"{ne} error(s)")
    check("lint warnings = 0", nw == 0, f"{nw} warning(s)", fatal=False)

    bad = []
    for f in glob.glob(os.path.join(site, "**/*.html"), recursive=True):
        if re.search(r"repeat\s*:\s*-1", open(f, encoding="utf-8").read()):
            bad.append(os.path.relpath(f, site))
    check("no infinite repeat", not bad, ", ".join(bad))

    pages = glob.glob(os.path.join(site, "compositions", "captions.html"))
    if pages:
        txt = open(pages[0], encoding="utf-8").read()
        pages_txt = re.split(r'<div id="kp\d+" class="kp"', txt)[1:]
        longest = max((len("".join(re.findall(r'<span class="base"[^>]*>(.*?)</span>', p)).replace(" ", "")) for p in pages_txt), default=0)
        check("karaoke page <= 34 chars", longest <= 34, f"longest {longest}")

    here = os.path.dirname(os.path.abspath(__file__))
    lc = a.layout or next((p for p in (os.path.join(here, "layout_check.mjs"), os.path.join(here, "..", "layout_check.mjs")) if os.path.exists(p)), "layout_check.mjs")
    if os.path.exists(lc):
        rc, out, err = run(["node", lc, os.path.join(site, "index.html"), "--json"], timeout=900)
        try:
            j = json.loads(out[out.index("{"):]); e, w = len(j.get("errors", [])), len(j.get("warnings", []))
            check("layout_check errors = 0", e == 0, f"{e} error(s), {w} warning(s)" + ("; first: " + json.dumps(j["errors"][0], ensure_ascii=False)[:160] if e else ""))
        except Exception:
            check("layout_check ran", rc == 0, (err or out)[-200:])
    else:
        check("layout_check found", False, lc, fatal=False)

    rc, out, err = run(["npx", "hyperframes", "check", "--json"], cwd=site, timeout=900)
    try:
        j = json.loads(out[out.index("{"):])
        summ = {k: f"{v.get('errorCount',0)}E/{v.get('warningCount',0)}W" for k, v in j.items()
                if isinstance(v, dict) and "errorCount" in v}
        check("hyperframes check (review: channel safe-zone 'outside_safe_zone' warnings are expected)", True,
              " ".join(f"{k}={v}" for k, v in summ.items()), fatal=False)
    except Exception:
        check("hyperframes check ran", False, (err or out)[-160:], fatal=False)

def post(a):
    f = a.mp4
    rc, out, _ = run(["ffprobe", "-v", "error", "-show_entries", "format=duration,size:stream=codec_type,codec_name:stream_disposition=attached_pic", "-of", "json", f])
    j = json.loads(out); dur = float(j["format"]["duration"]); mb = int(j["format"]["size"]) / 1048576
    check("duration", abs(dur - a.total) <= 0.15, f"{dur:.2f}s vs {a.total}s")
    pics = sum(1 for s in j["streams"] if s.get("disposition", {}).get("attached_pic") == 1)
    check("attached_pic cover", pics == 1, f"{pics}")
    check("audio stream", any(s["codec_type"] == "audio" for s in j["streams"]))
    check(f"size <= {a.max_mb} MB", mb <= a.max_mb, f"{mb:.1f} MiB")
    rc, out, err = run(["ffmpeg", "-v", "error", "-i", f, "-map", "0:v:0", "-map", "0:a", "-f", "null", "-"], timeout=900)
    check("decode errors = 0", not err.strip(), err.strip()[:160])
    rc, out, err = run(["ffmpeg", "-hide_banner", "-i", f, "-map", "0:a", "-af", "ebur128=peak=true", "-f", "null", "-"], timeout=900)
    I = re.findall(r"I:\s+(-?[\d.]+) LUFS", err); TP = re.findall(r"Peak:\s+(-?[\d.]+) dBFS", err)
    I = float(I[-1]) if I else 0; TP = float(TP[-1]) if TP else 0
    check("loudness -15..-13 LUFS", -15 <= I <= -13, f"{I} LUFS")
    check("true peak <= -0.5 dBTP", TP <= -0.5, f"{TP} dBTP")
    sheet = a.sheet or os.path.splitext(f)[0] + "_sheet.jpg"
    step = max(dur / 12, 0.5)
    run(["ffmpeg", "-y", "-v", "error", "-i", f, "-map", "0:v:0", "-vf", f"fps=1/{step:.3f},scale=270:-1,tile=4x3", "-frames:v", "1", "-q:v", "3", sheet])
    check("contact sheet (open it and look)", os.path.exists(sheet), sheet, fatal=False)

ap = argparse.ArgumentParser()
ap.add_argument("mode", choices=["pre", "post"])
ap.add_argument("--site", default="site"); ap.add_argument("--captions"); ap.add_argument("--layout")
ap.add_argument("--mp4"); ap.add_argument("--total", type=float); ap.add_argument("--max-mb", type=float, default=45)
ap.add_argument("--sheet")
a = ap.parse_args()
pre(a) if a.mode == "pre" else post(a)
fails = [r for r in results if not r[1] and r[3]]
print(f"\n{'GATE PASSED' if not fails else 'GATE FAILED: ' + ', '.join(r[0] for r in fails)}")
sys.exit(1 if fails else 0)
