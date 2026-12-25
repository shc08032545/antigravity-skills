"""ช็อตลิสต์ตอน ภาสาไทย 2485 — เวลาอิงจากเสียงพากย์ (captions.json)"""
from engine import *
TOTAL=73.3

def sign_layers(words,dy=0,par=1.0):
    o=[L("sign",0,dy,par=par)]
    for w in words: o.append(L(w,0,dy,pv=(540,480),par=par))
    return o
OLD=["w0","w1","w2","w3","w4"]; NEWW=["w0","w1n","w2n","w3n","w4"]
def front_bg(): return [L("bg_front")]

# ---------- shots: (start,end,fn(u,t,d)->(layers, cam(z,cx,cy))) ----------
@shot(0,2.95)
def s01(u,t,d):
    swap=1.95
    l=[L("bg_shop",par=.6)]+ch("shock" if u>swap else "chin","o" if u>swap else "think",540,1850,.8,t)
    if u<swap: l+= [L("t_old",pv=(540,430),par=0,s=1+.02*u)]
    else:
        k=(u-swap)/.3; sh=math.sin(u*60)*14*max(0,1-k)
        l+=[L("t_new",sh,0,.7+.3*back(k),pv=(540,430),par=0)]+pop("t_sub",u,swap+.12,0,645,pv=(540,680))
    z=mix(1.0,1.07,u/d) if u<swap else mix(1.09,1.12,(u-swap))
    return l,(z,540,960)
@shot(2.95,3.75)
def s02(u,t,d):
    return [L("bg_shop",par=.5)]+ch("shock","o",540,1760,1.0,t),(mix(2.0,2.25,eo(u/d)),*face_cam(540,1760,1.0))
@shot(3.75,6.22)
def s03(u,t,d):
    l=front_bg()+sign_layers(OLD)+ch("wave","smile",540,1735,.66,t,tilt=2)+pop("year2485",u,.9,0,1060,pv=(540,380))
    return l,(mix(1.0,1.08,u/d),540,960)
@shot(6.22,7.86)
def s04(u,t,d):
    fx,fy,s=540,1735,.66; c=face_cam(fx,fy,s)
    return front_bg()+ch("wave","happy",fx,fy,s,t,tilt=-3),(mix(2.35,2.55,u/d),c[0]+20,c[1]+25)
@shot(7.86,11.9)
def s05(u,t,d):
    l=front_bg()+[L("sign")]
    if u>=.95:
        for w in ("w0","w1"): l+=pop(w,u,.95,pv=(540,480),par=1,dur=.3)
    for w in ("w2","w3","w4"): l+=pop(w,u,2.1+{"w2":0,"w3":.18,"w4":.36}[w],pv=(540,480),par=1,dur=.3)
    return l,(mix(1.0,1.15,eo(u/d)),540,mix(960,620,eo(u/1.2)))
@shot(11.9,13.96)
def s06(u,t,d):
    l=front_bg()+sign_layers(OLD)+ch("paint","happy",470,1750,.74,t,tilt=-2)+pop("t_hand",u,.2,0,50,pv=(540,1360))
    return l,(mix(1.04,1.1,u/d),540,960)
@shot(13.96,16.3)
def s07(u,t,d):
    y=mix(1500,0,eo(u/.55))
    return [L("bg_table"),L("doc",0,y,par=1)]+pop("date29",u,.9,0,-120,pv=(540,360)),(mix(1.0,1.08,u/d),540,960)
@shot(16.3,19.15)
def s08(u,t,d):
    k=eo(clamp((u-1.2)/1.2))
    l=[L("bg_shop",par=.6)]+ch("hold","neutral",540,1800,.98,t)
    return l,(mix(1.1,1.48,k),540,mix(960,860,k))
def tiles(u,red,fall,head):
    l=[L("bg_teal",par=.3),L("keep",par=1)]
    for i in range(13):
        r0=red+i*.09; f0=fall+i*.06 if fall is not None else 1e9
        if u<r0: l.append(L(f"cut{i}"))
        else:
            x,y=45+90*(list("กขฃคฅฆงจฉชซฌญฎฏฐฑฒณดตถทธนบปผฝพฟภมยรลวศษสหฬอฮ").index("ฃฅฆฌฎฏฐฑฒณศษฬ"[i])%11)+45, 800+130*(list("กขฃคฅฆงจฉชซฌญฎฏฐฑฒณดตถทธนบปผฝพฟภมยรลวศษสหฬอฮ").index("ฃฅฆฌฎฏฐฑฒณศษฬ"[i])//11)
            dt=max(0,u-f0)
            l.append(L(f"cutr{i}",(i%3-1)*120*dt,1700*dt*dt-120*dt,1+.25*max(0,1-(u-r0)/.2),(i%5-2)*140*dt,pv=(x,y)))
    return l
@shot(19.15,21.3)
def s09(u,t,d):
    return tiles(u,.8,None,0)+pop("h44",u,0,pv=(540,470),par=0)+pop("h13",u,1.55,pv=(540,470)),(1.0,540,960)
@shot(21.3,23.49)
def s10(u,t,d):
    l=tiles(u+2.15,.8,2.45,0)
    l+=[L("h13",pv=(540,470),par=0)] if u<.95 else pop("h31",u,.95,pv=(540,470))
    return l,(1.0,540,960)
@shot(23.49,27.66)
def s11(u,t,d):
    at=[0,1.15,2.3,3.24]
    n=sum(u>=a for a in at)
    l=[L("bg_table",par=.5)]+ch("shock","o",540,2390,.82,t,tilt=(-4 if n%2 else 4))
    for i,a in enumerate(at):
        x=300+480*(i%2); y=520+440*(i//2)
        l+=pop(f"big{i}",u,a,pv=(x,y))+([L(f"bigx{i}",a=.8*clamp((u-a-.62)/.18),pv=(x,y),par=0)] if u>a+.62 else [])
    return l,(mix(1.0,1.06,u/d),540,960)
@shot(27.66,29.0)
def s12(u,t,d):
    return [L("bg_teal",par=.3)]+ch("chin","sad",760,2100,.82,t)+pop("sara_old",u,0,240,20,1.12,pv=(300,620))+pop("sara_x",u,.75,240,20,1.12,pv=(300,620),dur=.18),(mix(1.0,1.05,u/d),540,960)
@shot(29.0,31.48)
def s13(u,t,d):
    l=[L("bg_teal",par=.3),L("sara_old",a=.75,pv=(300,620),par=0),L("sara_x",a=.8,pv=(300,620),par=0)]
    l+=pop("sara_arrow",u,.1,pv=(540,590))+pop("sara_new",u,.3,pv=(780,620))+pop("ex",u,.95,0,0,pv=(540,1100))+pop("ex2",u,1.6,pv=(540,1340))
    return l,(mix(1.0,1.05,u/d),540,960)
@shot(31.48,33.34)
def s14(u,t,d):
    k=eo(clamp((u-.8)/1.0))
    fx,fy,s=540,1735,.66; c=face_cam(fx,fy,s)
    l=front_bg()+sign_layers(OLD)+ch("shock" if u>.8 else "idle","o" if u>.8 else "neutral",fx,fy,s,t,tilt=-9*eo(u/.5))
    return l,(mix(1.75,1.12,k),540,mix(c[1]+60,800,k))
@shot(33.34,36.4)
def s15(u,t,d):
    l=front_bg()+[L("sign"),L("w0",pv=(540,480)),L("w4",pv=(540,480))]
    for w,a,pv in (("w1",.15,(700,410)),("w2",.95,(262,545)),("w3",1.75,(458,545))):
        sw=a+.45
        if u<sw: l.append(L(w,pv=(540,480)))
        else: l+=pop(w+"n",u,sw,pv=pv,par=1)
        l+=pop(w+"r",u,a,pv=pv,par=1,dur=.2)
    return l,(mix(1.12,1.18,u/d),540,mix(620,600,u/d))
@shot(36.4,38.44)
def s16(u,t,d):
    return [L("bg_shop",par=.6)]+ch("hold","think",540,1850,.9,t,tilt=3)+pop("r_head",u,.1,pv=(540,360)),(mix(1.05,1.14,u/d),540,960)
@shot(38.44,43.66)
def s17(u,t,d):
    l=[L("bg_shop",par=.6)]+ch("chin","think" if u<3.2 else "smile",540,2420,.85,t,tilt=3*math.sin(u))
    l+=[L("r_head",pv=(540,360),par=0)]
    for i,a in enumerate((0,1.99,3.15)): l+=pop(f"r{i}",u,a,pv=(540,560+i*185))
    return l,(mix(1.0,1.06,u/d),540,960)
def window(u,t,march):
    return [L("bg_window"),L("army",-700+march*95,80,pv=(800,600),a=.92),L("winframe")]
@shot(43.66,46.05)
def s18(u,t,d):
    return window(u,t,u)+pop("hedge",u,.3,pv=(540,330))+ch("idle","neutral",760,2250,.8,t),(mix(1.0,1.1,u/d),540,900)
@shot(46.05,48.38)
def s19(u,t,d):
    return window(u,t,u+2.39)+[L("hedge",pv=(540,330),par=0)]+ch("chin","sad",540,1990,.86,t,tilt=-4),(mix(1.0,1.12,u/d),540,960)
@shot(48.38,52.37)
def s20(u,t,d):
    l=[L("bg_window"),L("board")]+[x for x in ch("shock" if 1.0<u<2.3 else "chin","o" if 1.0<u<2.3 else "sad",540,2360,.86,t)]
    l+=pop("hard",u,1.0,pv=(540,1160),par=1)
    return l,(mix(1.0,1.08,u/d),540,mix(960,900,u/d))
@shot(52.37,54.31)
def s21(u,t,d):
    return window(u,t,u+4)+ch("idle","sad",540,1760,1.0,t,tilt=-5),(mix(1.85,2.1,u/d),*face_cam(540,1760,1.0))
@shot(54.31,56.4)
def s22(u,t,d):
    return [L("bg_shop",par=.6)]+ch("desk","neutral",540,2000,.85,t,tilt=6)+pop("t_learn",u,.3,pv=(540,360)),(mix(1.02,1.2,u/d),540,mix(960,1060,u/d))
@shot(56.4,58.3)
def s23(u,t,d):
    l=[L("bg_table"),L("slate")]
    for i,a in enumerate((.05,.6,1.15)):
        if u>a: l.append(L(f"chalk{i}",a=clamp((u-a)/.3),pv=(540,660+190*i),s=1+.1*max(0,1-(u-a)/.3)))
    return l,(mix(1.0,1.1,u/d),540,880)
@shot(58.3,59.23)
def s24(u,t,d):
    return [L("bg_shop",par=.5)]+ch("desk","happy",540,1760,1.0,t,tilt=7),(mix(2.0,2.15,u/d),*face_cam(540,1760,1.0))
@shot(59.23,61.25)
def s25(u,t,d):
    l=[L("bg_teal",par=.3)]
    for k,y in enumerate((2485,2486,2487)):
        a=k*.55
        if u>=a:
            nxt=a+.55
            if k<2 and u>=nxt:
                dt=u-nxt
                if dt<.45: l.append(("__later",k,dt))
            else: l.append(L(f"cal{y}",pv=(540,860),par=0))
    fly=[x for x in l if x[0]=="__later"]; l=[x for x in l if x[0]!="__later"]
    for _,k,dt in fly: l.append(L(f"cal{2485+k}",-900*dt,1400*dt*dt-200*dt,1,-60*dt,1-dt/.45,pv=(540,860),par=0))
    l+=pop("t_2y",u,.3,pv=(540,1330))+pop("t_gov",u,1.2,pv=(540,360))
    return l,(mix(1.0,1.05,u/d),540,960)
@shot(61.25,65.46)
def s26(u,t,d):
    l=[L("bg_table"),L("doc",0,120,.96)]+pop("date2487",u,.25,0,-40,pv=(540,360))
    return l,(mix(1.0,1.14,u/d),540,mix(960,1000,u/d))
@shot(65.46,67.07)
def s27(u,t,d):
    shake=math.sin(u*55)*16*max(0,1-(u-.2)/.3) if u>.2 else 0
    l=[L("bg_table"),L("doc",shake,120,.96),L("date2487",0,-40,pv=(540,360),par=0)]
    if u>.05: l.append(L("stamp_cancel",shake,120,mix(2.4,1,eo((u-.05)/.18)),a=clamp((u-.05)/.1)))
    return l,(mix(1.12,1.18,u/d),540,1040)
@shot(67.07,69.07)
def s28(u,t,d):
    l=front_bg()+[L("sign"),L("w0",pv=(540,480)),L("w4",pv=(540,480))]
    for w,a in (("w1",.45),("w2",.95),("w3",1.35)):
        l.append(L(w+"n" if u<a else w,pv=(540,480)))
    keys=[(0,880,900),(.3,720,420),(.6,640,470),(.85,300,540),(1.1,240,590),(1.3,450,540),(1.55,500,600),(2.0,820,900)]
    for (t0,x0,y0),(t1,x1,y1) in zip(keys,keys[1:]):
        if t0<=u<t1: k=(u-t0)/(t1-t0); bx,by=mix(x0,x1,k),mix(y0,y1,k)+22*math.sin(u*34)
    if u>=2.0: bx,by=820,900
    l.append(L("bigbrush",bx-540,by-960,.82,pv=(540,960)))
    l+=pop("t_again",u,.5,0,600,pv=(540,760))
    return l,(mix(1.08,1.12,u/d),540,660)
@shot(69.07,TOTAL)
def s29(u,t,d):
    l=[L("bg_shop",par=.6)]+ch("wave","smile" if u<3.2 else "happy",540,1900,.82,t,tilt=2*math.sin(u*1.3))+pop("q",u,0,pv=(540,440))
    return l,(mix(1.0,1.07,u/d),540,960)

