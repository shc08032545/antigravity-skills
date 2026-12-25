"""compositor — python3 compositor.py <episode_dir> shots | stills [t...] | render   (รันในโฟลเดอร์งานที่มี art/)"""
import sys,os,json,subprocess,pathlib
from multiprocessing import get_context
sys.path.insert(0,os.path.abspath(sys.argv[1]))
from engine import *
import shots
TOTAL=shots.TOTAL
def fr(t): return frame(t,OVER,TOTAL)
def render(part):
    i0,i1,path=part
    p=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","bgr24","-s","1080x1920","-r",str(FPS),"-i","-","-c:v","libx264","-preset","veryfast","-crf","20","-maxrate","4500k","-bufsize","9000k","-pix_fmt","yuv420p",path],stdin=subprocess.PIPE)
    for i in range(i0,i1): p.stdin.write(fr((i+.5)/FPS).tobytes())
    p.stdin.close(); p.wait(); return p.returncode
if __name__=="__main__":
    mode=sys.argv[2]; os.makedirs("qa",exist_ok=True); os.makedirs("out",exist_ok=True)
    if mode=="shots":
        json.dump([[f.__name__,a,b] for a,b,f in SH],open("shots.json","w"))
    elif mode=="stills":
        from PIL import Image,ImageDraw
        ts=[float(x) for x in sys.argv[3:]] or [a+(b-a)*.8 for a,b,f in SH]
        cols=6; W,H=270,480; sheet=Image.new("RGB",(cols*W,((len(ts)-1)//cols+1)*H))
        for k,t in enumerate(ts):
            im=Image.fromarray(fr(t)[:,:,::-1]).resize((W,H)); ImageDraw.Draw(im).text((6,H-14),f"{k+1}  {t:.1f}",fill="white"); sheet.paste(im,((k%cols)*W,(k//cols)*H))
        sheet.save("qa/sheet.jpg",quality=88)
    else:
        n=int(TOTAL*FPS); m=n//4; parts=[(k*m,(k+1)*m if k<3 else n,f"out/p{k}.mp4") for k in range(4)]
        with get_context("spawn").Pool(2) as pool: print(pool.map(render,parts))
        open("out/list.txt","w").write("".join(f"file 'p{k}.mp4'\n" for k in range(4)))
        subprocess.run(["ffmpeg","-y","-loglevel","error","-f","concat","-safe","0","-i","out/list.txt","-c","copy","out/video.mp4"],check=True)
