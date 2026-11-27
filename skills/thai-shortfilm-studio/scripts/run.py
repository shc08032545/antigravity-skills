#!/usr/bin/env python3
"""Usage: python3 run.py <story_module> <out_prefix> [out_dir]
Run from the folder that holds your story .py file (e.g. copy templates/example_story.py to my_story.py).
Writes: <prefix>.md, <prefix>_assets_master_prompt.txt, <prefix>_thumbnail_T2.txt,
        <prefix>_title_hashtags.md, <prefix>_asset_qa_checklist.md, <prefix>_dashboard.html."""
import sys, os, importlib
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, os.getcwd())
from lib_drama import verify, build_md, build_assets
import make_extras as X
import make_dashboard as D

mod = importlib.import_module(sys.argv[1]); P = mod.P
prefix = sys.argv[2]; outdir = sys.argv[3] if len(sys.argv) > 3 else "."
os.makedirs(outdir, exist_ok=True)
path = lambda s: os.path.join(outdir, prefix + s)

n = verify(P)
print("problems:", n)
if n: sys.exit(1)
build_md(P, path(".md"))
print("assets:", build_assets(P, path("_assets_master_prompt.txt")))
thumb_text = X.thumbnail(P) if "thumb" in P else ""
if "thumb" in P: open(path("_thumbnail_T2.txt"), "w", encoding="utf-8").write(thumb_text)
if "post" in P: open(path("_title_hashtags.md"), "w", encoding="utf-8").write(X.post(P))
open(path("_asset_qa_checklist.md"), "w", encoding="utf-8").write(X.qa(P))
assets_text = open(path("_assets_master_prompt.txt"), encoding="utf-8").read()
open(path("_dashboard.html"), "w", encoding="utf-8").write(D.build_dashboard(P, prefix, assets_text, thumb_text))
bad = X.pronoun_lint(open(path(".md"), encoding="utf-8").read())
print("pronouns in scene boxes:", len(bad))
for b in bad[:10]: print("  ", b)
hook = X.hook_check(P)
print(X.format_hook_cli(hook))
