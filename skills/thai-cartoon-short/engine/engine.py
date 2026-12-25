"""engine — compositor: โหลดเลเยอร์ กล้อง ท่าตัวละคร pop-in และ @shot"""
import json,math,os,numpy as np,cv2
cv2.setNumThreads(1)
FPS=30
_sc={}
def scales():
    if not _sc: _sc.update(json.load(open("art/scales.json")))
    return _sc
_c={}
def load(n):
    if n not in _c:
        im=cv2.imread(f"art/{n}.png",cv2.IMREAD_UNCHANGED)
        if im.shape[2]==3: im=cv2.cvtColor(im,cv2.COLOR_BGR2BGRA)
        a=im[:,:,3]; ys,xs=np.nonzero(a); x0,x1,y0,y1=xs.min(),xs.max()+1,ys.min(),ys.max()+1
        im=im[y0:y1,x0:x1].copy(); im[:,:,:3]=(im[:,:,:3].astype(np.uint16)*im[:,:,3:4]//255).astype(np.uint8)
        _c[n]=(im,x0,y0)
    return _c[n]
def T(x,y): return np.array([[1,0,x],[0,1,y],[0,0,1]],float)
def S(x,y=None): return np.diag([x,x if y is None else y,1.0])
def Rz(d):
    a=math.radians(d); return np.array([[math.cos(a),-math.sin(a),0],[math.sin(a),math.cos(a),0],[0,0,1]],float)
# layer = (name, M asset->world, alpha, parallax)
def L(n,x=0,y=0,s=1,rot=0,a=1,pv=(540,960),par=1.0): return (n,T(pv[0]+x,pv[1]+y)@Rz(rot)@S(s)@T(-pv[0],-pv[1]),a,par)
FEET=(542,1755); NECK=(542,690)
def ch(pose,mood,fx,fy,s,t,tilt=0.0,a=1.0,par=1.0,bounce=True):
    br=1+0.006*math.sin(2*math.pi*t/3.0) if bounce else 1
    base=T(fx,fy)@S(s)
    body=base@S(1,br)@T(-FEET[0],-FEET[1])
    dy=(NECK[1]-FEET[1])*(br-1)
    nod=1.1*math.sin(2*math.pi*t/2.6)
    blink=(t%3.1)>2.96 and mood!="happy"
    hd=base@T(NECK[0]-FEET[0],NECK[1]-FEET[1]+dy)@Rz(tilt+nod)@T(-NECK[0],-NECK[1])
    out=[(f"body_{pose}",body,a,par),(f"head_{mood}{'_b' if blink else ''}",hd,a,par)]
    if os.path.exists(f"art/front_{pose}.png"): out.append((f"front_{pose}",body,a,par))
    return out
def face_cam(fx,fy,s): return (fx, fy-(FEET[1]-505)*s)
def clamp(x,a=0,b=1): return max(a,min(b,x))
def eo(x): x=clamp(x); return 1-(1-x)**3
def back(x): x=clamp(x); c=1.9; return 1+(c+1)*(x-1)**3+c*(x-1)**2
def pop(n,u,at,x=0,y=0,s=1,pv=(540,960),dur=.28,par=0.0,rot=0):
    if u<at: return []
    k=(u-at)/dur
    return [L(n,x,y,s*(0.55+0.45*back(k)),rot,clamp(k*2.5),pv,par)]
def mix(a,b,k): return a+(b-a)*k

SH=[]
def shot(a,b):
    def deco(f): SH.append((a,b,f)); return f
    return deco
C=(540,960)

OVER=[L("vig",par=0),L("brand",par=0),L("sim",par=0)]
def blit(dst,n,M,alpha,z,cx,cy,par):
    if alpha<=0.004: return
    im,ox,oy=load(n); zp=1+(z-1)*par; cpx=540+(cx-540)*par; cpy=960+(cy-960)*par
    cam=T(540,960)@S(zp)@T(-cpx,-cpy)
    A=cam@M@S(1/scales()[n])@T(ox,oy)
    h,w=im.shape[:2]; pts=A@np.array([[0,w,w,0],[0,0,h,h],[1,1,1,1]],float)
    x0=max(0,int(pts[0].min())-1); x1=min(1080,int(pts[0].max())+2); y0=max(0,int(pts[1].min())-1); y1=min(1920,int(pts[1].max())+2)
    if x1<=x0 or y1<=y0: return
    B=T(-x0,-y0)@A
    src=cv2.warpAffine(im,B[:2],(x1-x0,y1-y0),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT,borderValue=0)
    if alpha<.999: src=cv2.convertScaleAbs(src,alpha=alpha)
    roi=dst[y0:y1,x0:x1]
    ia=cv2.cvtColor(255-src[:,:,3],cv2.COLOR_GRAY2BGR)
    dst[y0:y1,x0:x1]=cv2.add(src[:,:,:3],cv2.multiply(roi,ia,scale=1/255))
def frame(t,OVER,TOTAL):
    for a,b,f in SH:
        if a<=t<b: break
    layers,(z,cx,cy)=f(t-a,t,b-a)
    # keep the camera inside the canvas
    hw,hh=540/z,960/z; cx=clamp(cx,hw,1080-hw); cy=clamp(cy,hh,1920-hh)
    out=np.zeros((1920,1080,3),np.uint8)
    for n,M,al,par in layers+OVER: blit(out,n,M,al,z,cx,cy,par)
    if t>TOTAL-.4: out=cv2.convertScaleAbs(out,alpha=max(.0,min(1,(TOTAL-t)/.4*.5+.5)))
    return out
