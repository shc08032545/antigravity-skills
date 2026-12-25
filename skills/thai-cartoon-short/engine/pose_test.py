import json,os,subprocess
import pathlib
from lung import *
HERE=pathlib.Path(__file__).resolve().parent
man=[]; cw=1200
os.makedirs("qa/pose",exist_ok=True)
for n,m in zip(POSES,["smile","neutral","o","neutral","think","happy","neutral"]):
    body,front=pose(n)
    html=f'<!doctype html><meta charset="utf-8"><style>@font-face{{font-family:NT;font-weight:900;src:url({(HERE.parent/"fonts").as_uri()}/noto-sans-thai-thai-900-normal.woff2)}}html,body{{margin:0;background:#8FAE9E}}</style><svg width="1200" height="1920" viewBox="0 0 1200 1920">{DEFS}{body}{head(m)}{front}</svg>'
    f=os.path.abspath(f"qa/pose/{n}.html"); open(f,"w").write(html); man.append(dict(html=f,png=f[:-4]+"png",w=1200,h=1920,scale=.5))
json.dump(man,open("qa/pose/m.json","w")); subprocess.run(["node",str(HERE/"render.cjs"),"qa/pose/m.json"],check=True)
from PIL import Image
S_=Image.new("RGB",(2400,1920),"white")
for i,n in enumerate(POSES): S_.paste(Image.open(f"qa/pose/{n}.png"),((i%4)*600,(i//4)*960))
S_.resize((1600,1280)).save("qa/pose_sheet.jpg",quality=90)
