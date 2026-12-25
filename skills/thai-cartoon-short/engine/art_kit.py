"""art_kit — ตัวช่วยวาด + ชิ้นส่วนลุงแดง + ฉากพื้นฐาน + overlay ; ตอนใหม่ import * จากไฟล์นี้"""
import json,os,subprocess,random
from lung import *
import pathlib, sys
F9=(pathlib.Path(__file__).resolve().parent.parent/"fonts").as_uri()+"/"
CSS=''.join(f'@font-face{{font-family:{fam};font-weight:{w};src:url({F9}noto-{n}-thai-thai-{w}-normal.woff2)}}@font-face{{font-family:{fam}L;font-weight:{w};src:url({F9}noto-{n}-thai-latin-{w}-normal.woff2)}}'
            for fam,n,w in (("NT","sans",900),("NT","sans",700),("NS","serif",900)))
SANS="NT, NTL, 'Noto Sans CJK JP'"; SERIF="NS, NSL, 'Noto Serif CJK JP'"
INK="#3A2214"; CREAM="#FFF3D6"; RED="#B52E22"
def T(x,y,s,size,fill=INK,w=900,fam=SANS,anchor="middle",stroke=None,sw=0,extra=""):
    st=f'stroke="{stroke}" stroke-width="{sw}" paint-order="stroke" stroke-linejoin="round"' if stroke else ''
    return f'<text x="{x}" y="{y}" font-family="{fam}" font-weight="{w}" font-size="{size}" fill="{fill}" text-anchor="{anchor}" {st} {extra}>{s}</text>'
def R(x,y,w,h,fill,rx=0,stroke=L,sw=0,extra=""): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" {extra}/>'
def card(cx,cy,w,h,fill=CREAM,sw=8,stroke=INK): return R(cx-w/2+10,cy-h/2+14,w,h,"#1E0F08",28,extra='opacity=".28"')+R(cx-w/2,cy-h/2,w,h,fill,28,stroke,sw)
A={}   # name -> (svg body, w, h, scale)
def add(n,body,w=1080,h=1920,scale=1.25): A[n]=(body,w,h,scale)

# ---- character
for p in POSES:
    b,f=pose(p); add("body_"+p,b,1200,1920,1.6)
    if f: add("front_"+p,f,1200,1920,1.6)
for m in MOODS:
    add(f"head_{m}",head(m),1200,1920,2.0); add(f"head_{m}_b",head(m,True),1200,1920,2.0)

# ---- ฉากพื้นฐาน
def sunwash(): return '<radialGradient id="sw" cx=".12" cy=".18" r=".95"><stop offset="0" stop-color="#FFE3A8" stop-opacity=".6"/><stop offset="1" stop-color="#FFE3A8" stop-opacity="0"/></radialGradient><rect width="1080" height="1920" fill="url(#sw)"/>'
def wood(c1="#9A6B42",c2="#7E5433"):
    random.seed(4); o=R(0,0,1080,1920,c1)
    for x in range(0,1080,216):
        o+=R(x,0,108,1920,c2,extra='opacity=".45"')+S(f"M{x} 0V1920","#5A3820",6,.6)
        for _ in range(14):
            px=x+random.randint(10,200); py=random.randint(0,1850); o+=S(f"M{px} {py} q{random.randint(-10,10)} 40 0 {random.randint(60,160)}","#6A4426",3,.4)
    return o+sunwash()
def plain(c1,c2):
    return lg("pl"+c1[1:],[(0,c1),(1,c2)],0,1)+R(0,0,1080,1920,f"url(#pl{c1[1:]})")+sunwash()
add("bg_teal",plain("#4F8784","#C9CFA8"))
# ---- overlays
add("brand",R(36,86,330,84,"#1E0F08",42,extra='opacity=".55"')+T(201,143,"เรื่องลับไทย",46,CREAM),scale=1.25)
add("sim",R(48,1590,230,64,"#1E0F08",32,extra='opacity=".5"')+T(163,1634,"ภาพจำลอง",36,CREAM,700),scale=1.25)
add("vig",'<radialGradient id="vg" cx=".5" cy=".47" r=".75"><stop offset=".62" stop-color="#2A140A" stop-opacity="0"/><stop offset="1" stop-color="#2A140A" stop-opacity=".42"/></radialGradient><rect width="1080" height="1920" fill="url(#vg)"/>',scale=1.0)

def render_assets():
    os.makedirs("art",exist_ok=True); man=[]; only=sys.argv[1:]
    for n,(body,w,h,sc) in A.items():
        if only and n not in only: continue
        html=f'<!doctype html><meta charset="utf-8"><style>{CSS}html,body{{margin:0;background:transparent}}</style><svg width="{w}" height="{h}" viewBox="0 0 {w} {h}">{DEFS}{body}</svg>'
        f=os.path.abspath(f"art/{n}.html"); open(f,"w").write(html); man.append(dict(html=f,png=f[:-4]+"png",w=w,h=h,scale=sc))
    json.dump(man,open("art/man.json","w"))
    json.dump({n:v[3] for n,v in A.items()},open("art/scales.json","w"))
    here = pathlib.Path(__file__).resolve().parent
    env = dict(os.environ)
    tk_nm = "/home/antigravity/video-toolkit/node_modules"
    if os.path.isdir(tk_nm):
        env["NODE_PATH"] = os.pathsep.join(filter(None, [env.get("NODE_PATH", ""), tk_nm]))
    renderer = "render_resvg.cjs" if env.get("USE_RESVG", "0") == "1" else "render.cjs"
    subprocess.run(["node", str(here / renderer), "art/man.json"], check=True, env=env)
    print(len(man),"assets")
