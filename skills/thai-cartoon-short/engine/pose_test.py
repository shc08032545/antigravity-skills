"""pose_test.py v3 — Renders ALL poses in lung.py + all 4 moods of เจ้าส้ม (cat.py) into qa/pose_sheet.jpg"""
import json, math, os, pathlib, subprocess
from PIL import Image, ImageDraw
from lung import *
from cat import CAT_MOODS, cat_svg

HERE = pathlib.Path(__file__).resolve().parent
man = []
os.makedirs("qa/pose", exist_ok=True)

mood_map = {
    "wave": "smile", "idle": "neutral", "shock": "o", "hold": "neutral",
    "chin": "think", "paint": "happy", "desk": "neutral",
    "point_up": "look_up", "shrug": "smile", "hold_prop": "happy",
}

for n in POSES:
    m = mood_map.get(n, "smile")
    body, front = pose(n)
    html = (
        f'<!doctype html><meta charset="utf-8"><style>@font-face{{font-family:NT;font-weight:900;'
        f'src:url({(HERE.parent/"fonts").as_uri()}/noto-sans-thai-thai-900-normal.woff2)}}'
        f'html,body{{margin:0;background:#8FAE9E}}</style>'
        f'<svg width="1200" height="1920" viewBox="0 0 1200 1920">{DEFS}{body}{head(m)}{front}</svg>'
    )
    f = os.path.abspath(f"qa/pose/{n}.html")
    open(f, "w").write(html)
    man.append(dict(html=f, png=f[:-4] + "png", w=1200, h=1920, scale=0.4))

for cm in CAT_MOODS:
    html = (
        f'<!doctype html><meta charset="utf-8"><style>html,body{{margin:0;background:#DFD5B4}}</style>'
        f'<svg width="600" height="600" viewBox="0 0 600 600">{cat_svg(cm)}</svg>'
    )
    f = os.path.abspath(f"qa/pose/cat_{cm}.html")
    open(f, "w").write(html)
    man.append(dict(html=f, png=f[:-4] + "png", w=600, h=600, scale=0.8))

json.dump(man, open("qa/pose/m.json", "w"))
env = dict(os.environ)
env["NODE_PATH"] = os.pathsep.join(filter(None, [
    env.get("NODE_PATH", ""),
    "/home/antigravity/thai-cartoon-episodes/banknote2488/work/node_modules",
    "/home/antigravity/video-toolkit/node_modules",
]))
subprocess.run(["node", str(HERE / "render.cjs"), "qa/pose/m.json"], check=True, env=env)

# Compose 5x2 pose sheet + 4-cat bottom strip
tw, th = 360, 576
cols = 5
rows = math.ceil(len(POSES) / cols)
cat_h = 360
sheet = Image.new("RGB", (cols * tw, rows * th + cat_h), "#F4E8CC")
draw = ImageDraw.Draw(sheet)

for i, n in enumerate(POSES):
    im = Image.open(f"qa/pose/{n}.png").resize((tw, th))
    x0, y0 = (i % cols) * tw, (i // cols) * th
    sheet.paste(im, (x0, y0))
    draw.rectangle([x0 + 8, y0 + 8, x0 + 185, y0 + 40], fill="#3A2214")
    draw.text((x0 + 18, y0 + 16), f"{n} ({mood_map.get(n,'smile')})", fill="#FFF3D6")

for i, cm in enumerate(CAT_MOODS):
    im = Image.open(f"qa/pose/cat_{cm}.png").resize((cat_h, cat_h))
    x0, y0 = i * (cols * tw // 4) + 45, rows * th
    sheet.paste(im, (x0, y0))
    draw.rectangle([x0 + 8, y0 + 8, x0 + 150, y0 + 38], fill="#B52E22")
    draw.text((x0 + 18, y0 + 16), f"cat_{cm}", fill="#FFF3D6")

sheet.save("qa/pose_sheet.jpg", quality=90)
print("Wrote qa/pose_sheet.jpg", sheet.size)
