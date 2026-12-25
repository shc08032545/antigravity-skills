# ลุงแดง v3 — layered parts (body / front arms / head by mood / Rhubarb lip-sync mouths).
# Char coords: feet (542,1755), neck pivot (542,690)
import random, math, re
L="#4A2A1C"
def P(d,fill,sw=3.5,stroke=L,extra=""): return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round" {extra}/>'
def S(d,color,sw=4,op=1): return f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" opacity="{op}"/>'
def F(d,color,op=1,blur=0):
    b=f' filter="url(#b{blur})"' if blur else ''
    return f'<path d="{d}" fill="{color}" opacity="{op}"{b}/>'
def clipped(cid,d,inner): return f'<clipPath id="{cid}"><path d="{d}"/></clipPath><g clip-path="url(#{cid})">{inner}</g>'
def lg(i,stops,x2=1,y2=0): return f'<linearGradient id="{i}" x1="0" y1="0" x2="{x2}" y2="{y2}">'+''.join(f'<stop offset="{o}" stop-color="{c}"/>' for o,c in stops)+'</linearGradient>'
DEFS=('<defs>'+lg("skin",[(0,"#F0BE92"),(.6,"#DFA172"),(1,"#C27F55")])+lg("shirt",[(0,"#FFF9EC"),(.62,"#EFE6D3"),(1,"#CDBFA8")])
 +lg("pant",[(0,"#4E6B86"),(.55,"#37506B"),(1,"#24384F")])+lg("red",[(0,"#D2503F"),(1,"#8E2A24")],1,1)
 +'<radialGradient id="cheek"><stop offset="0" stop-color="#E4675A" stop-opacity=".45"/><stop offset="1" stop-color="#E4675A" stop-opacity="0"/></radialGradient>'
 +'<radialGradient id="iris" cx=".5" cy=".65" r=".65"><stop offset="0" stop-color="#9A5A2C"/><stop offset=".7" stop-color="#4A2614"/><stop offset="1" stop-color="#24120A"/></radialGradient>'
 +''.join(f'<filter id="b{n}" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="{n}"/></filter>' for n in (3,9,18))+'</defs>')

def legs():
    o='<ellipse cx="545" cy="1752" rx="290" ry="42" fill="#2A160C" opacity=".4" filter="url(#b18)"/>'
    for cx in (452,630):
        o+=P(f"M{cx-86} 1734 C{cx-92} 1766 {cx-40} 1772 {cx} 1770 C{cx+40} 1772 {cx+72} 1762 {cx+66} 1736 C{cx+30} 1752 {cx-50} 1752 {cx-86} 1734Z","#6B3F25")
        o+=P(f"M{cx-42} 1640 C{cx-44} 1685 {cx-66} 1700 {cx-72} 1722 C{cx-78} 1748 {cx-52} 1756 {cx-20} 1754 C{cx+20} 1754 {cx+56} 1750 {cx+52} 1724 C{cx+48} 1700 {cx+36} 1680 {cx+38} 1640Z","url(#skin)")
        for k in (-44,-20,4): o+=S(f"M{cx+k} 1736 q3 10 0 18",L,2.5,.7)
        o+=S(f"M{cx-60} 1718 Q{cx-10} 1690 {cx+46} 1718","#8E2A24",16)
    pants="M388 1130 C372 1290 372 1480 392 1662 C430 1676 480 1676 514 1664 C520 1540 528 1420 543 1330 C556 1420 566 1540 572 1664 C608 1676 660 1676 694 1662 C712 1470 712 1290 694 1130Z"
    o+=P(pants,"url(#pant)")
    sh=F("M543 1200 C530 1330 505 1500 500 1672 L540 1672 C545 1500 552 1420 560 1340Z","#14263A",.55,9)+F("M380 1130 H710 V1188 C600 1215 480 1212 380 1185Z","#14263A",.5,9)
    for d in ("M420 1250 C440 1330 432 1420 410 1500","M660 1270 C636 1360 650 1470 676 1540","M430 1590 C460 1606 485 1600 505 1585","M580 1590 C610 1606 645 1602 680 1584","M500 1240 C520 1275 535 1290 543 1325"): sh+=S(d,"#14263A",7,.55)
    sh+=F("M400 1200 C388 1330 390 1500 402 1650 L424 1650 C412 1500 414 1340 432 1210Z","#7C9AB4",.5,9)
    return o+clipped("cp",pants,sh)

def neck():
    return P("M486 620 C490 680 488 712 470 738 C505 790 575 790 612 738 C594 712 592 680 596 620Z","url(#skin)")+F("M486 630 C510 688 570 690 596 634 L594 694 C565 726 515 726 490 694Z","#9C5A38",.55,3)

# ---------- arms ----------
ARM_L_DOWN=("M322 960 C310 1020 304 1085 306 1140 C292 1170 284 1205 290 1240 C292 1258 308 1256 310 1238 C312 1222 316 1208 322 1200 "
 "C318 1232 314 1272 322 1290 C330 1304 343 1294 343 1278 C344 1296 354 1308 366 1298 C374 1290 372 1272 374 1262 C378 1284 396 1286 399 1266 C404 1232 402 1190 388 1150 C392 1090 398 1030 404 975Z")
def arm_down(left=True):
    a=F("M368 970 C372 1040 366 1100 370 1150 C384 1190 390 1230 386 1268 L410 1260 L412 970Z","#A8643F",.45,3)
    for d in ("M343 1278 C342 1252 343 1232 346 1215","M374 1262 C372 1240 368 1222 364 1208","M322 1200 C330 1185 338 1175 350 1172"): a+=S(d,"#9C5A38",3.5,.75)
    g=P(ARM_L_DOWN,"url(#skin)")+clipped("cal" if left else "cal2",ARM_L_DOWN,a)
    return g if left else f'<g transform="translate(1084 0) scale(-1 1)">{g}</g>'
ARM_WAVE=("M742 990 C778 1000 812 984 828 950 C846 910 862 884 878 862 C908 848 932 826 944 800 C956 780 972 764 980 748 C986 734 972 726 962 736 C952 748 944 760 934 770 "
 "C944 744 956 720 960 702 C962 686 944 682 938 696 C930 716 922 738 914 754 C918 724 926 692 926 672 C925 656 906 656 903 672 C900 696 896 726 890 746 "
 "C888 720 886 696 880 682 C874 668 857 674 860 690 C864 712 866 740 866 766 C858 782 850 788 846 786 C836 772 826 756 814 756 C800 758 802 772 810 784 C822 800 828 818 830 836 C816 862 794 892 776 916 C764 918 748 914 736 908Z")
def arm_wave():
    a=F("M742 995 C790 1000 815 980 832 945 C850 908 864 884 884 866 L872 858 C846 890 830 940 790 965 C770 976 752 978 740 976Z","#A8643F",.5,3)
    for d in ("M846 786 C862 804 868 826 866 848","M868 786 C884 798 906 800 922 790","M890 746 L886 768","M914 754 L908 774","M934 770 L926 788"): a+=S(d,"#9C5A38",3.5,.7)
    return P(ARM_WAVE,"url(#skin)")+clipped("car",ARM_WAVE,a)

# hand templates, wrist at (0,0), fingers toward -y, pinky +x; from (27,1) to (-27,-1)
def _xf(path,c,ang,mid):
    ca,sa=math.cos(ang),math.sin(ang); nums=re.findall(r'[-\d.]+|[A-Za-z]',path); out=[];buf=[]
    for t in nums:
        if t.isalpha(): out.append(t); continue
        buf.append(float(t))
        if len(buf)==2:
            x,y=buf[0]-mid[0],buf[1]-mid[1]; out.append(f"{c[0]+x*ca-y*sa:.1f} {c[1]+x*sa+y*ca:.1f}"); buf=[]
    return " ".join(out)
_wave_seg=ARM_WAVE[ARM_WAVE.index("C908 848"):ARM_WAVE.index("C816 862")]
OPEN_HAND=_xf(_wave_seg,(0,0),math.radians(-26),(854,849))
OPEN_LINES=[_xf(d,(0,0),math.radians(-26),(854,849)) for d in ("M846 786 C862 804 868 826 866 848","M868 786 C884 798 906 800 922 790","M890 746 L886 768","M914 754 L908 774","M934 770 L926 788")]
FIST_HAND="C 36 -14 44 -34 40 -52 C 36 -70 16 -78 0 -74 C -18 -80 -38 -68 -40 -52 C -48 -36 -42 -14 -27 -1"
FIST_LINES=["M -34 -50 C -18 -40 0 -38 10 -28","M -20 -74 C -18 -66 -18 -60 -16 -54","M 0 -74 C 2 -66 2 -60 4 -54","M 20 -70 C 22 -64 22 -58 22 -52","M -28 -55 C -8 -48 16 -48 34 -54"]
# Continuous pointing hand: curled pinky/ring/middle on +x, straight index finger up at -y, tucked thumb on -x
POINT_HAND=(
    "C 38 -14 42 -36 34 -52 C 28 -64 16 -64 12 -52 "
    "C 12 -78 12 -112 4 -126 C -2 -134 -14 -132 -16 -120 C -18 -104 -16 -76 -16 -54 "
    "C -28 -56 -40 -44 -40 -28 C -40 -14 -34 -4 -27 -1"
)
POINT_LINES=[
    "M 12 -52 C 18 -44 22 -36 20 -26",
    "M 24 -48 C 28 -40 30 -32 28 -24",
    "M -16 -54 C -4 -44 10 -44 22 -50",
    "M -28 -36 C -16 -32 -6 -28 2 -20",
]
def _rot(v,a): return (v[0]*math.cos(a)-v[1]*math.sin(a), v[0]*math.sin(a)+v[1]*math.cos(a))
def forearm(cid,E,W,hand="fist",hdir=None,mirror=False,extra=""):
    """one continuous outline: elbow -> wrist -> hand -> wrist -> elbow. mirror flips the hand (viewer-left arm)."""
    dx,dy=W[0]-E[0],W[1]-E[1]; m=math.hypot(dx,dy); d=(dx/m,dy/m); n=(-d[1],d[0])
    h=hdir or d; hm=math.hypot(*h); h=(h[0]/hm,h[1]/hm); ang=math.atan2(h[0],-h[1]); nh=_rot((1,0),ang)
    we,ww=42,27
    def tr(path):
        nums=re.findall(r'[-\d.]+|[A-Za-z]',path); out=[];buf=[]
        for t in nums:
            if t.isalpha(): out.append(t); continue
            buf.append(float(t))
            if len(buf)==2:
                x,y=buf; x=-x if mirror else x; r=_rot((x,y),ang); out.append(f"{W[0]+r[0]:.1f} {W[1]+r[1]:.1f}"); buf=[]
        return " ".join(out)
    body = OPEN_HAND if hand=="open" else (POINT_HAND if hand=="point" else FIST_HAND)
    lines_h = OPEN_LINES if hand=="open" else (POINT_LINES if hand=="point" else FIST_LINES)
    sgn = -1 if mirror else 1
    a=(E[0]+sgn*n[0]*we, E[1]+sgn*n[1]*we); b=(W[0]+sgn*nh[0]*ww, W[1]+sgn*nh[1]*ww)
    c=(W[0]-sgn*nh[0]*ww, W[1]-sgn*nh[1]*ww); e=(E[0]-sgn*n[0]*we, E[1]-sgn*n[1]*we)
    mid=((E[0]+W[0])/2,(E[1]+W[1])/2)
    q1=(mid[0]+sgn*n[0]*44, mid[1]+sgn*n[1]*44); q2=(mid[0]-sgn*n[0]*44, mid[1]-sgn*n[1]*44)
    path=(f"M{a[0]:.1f} {a[1]:.1f} Q{q1[0]:.1f} {q1[1]:.1f} {b[0]:.1f} {b[1]:.1f} "+tr(body)+
          f" Q{q2[0]:.1f} {q2[1]:.1f} {e[0]:.1f} {e[1]:.1f} "
          f"C{e[0]-d[0]*50:.1f} {e[1]-d[1]*50:.1f} {a[0]-d[0]*50:.1f} {a[1]-d[1]*50:.1f} {a[0]:.1f} {a[1]:.1f}Z")
    inner=S(f"M{e[0]:.0f} {e[1]:.0f} Q{q2[0]:.0f} {q2[1]:.0f} {c[0]:.0f} {c[1]:.0f}","#A8643F",22,.45)
    for l in lines_h: inner+=S(tr(l),"#9C5A38",3.5,.75)
    return P(path,"url(#skin)")+clipped(cid,path,inner)+extra

# ---------- shirt with selectable sleeves ----------
SL_L={"down":"C420 744 362 752 338 796 C312 842 296 918 298 996 C332 1014 378 1020 414 1010 C418 968 424 932 430 908",
      "out":"C436 742 394 748 366 772 C324 808 298 884 284 962 C308 1000 344 1020 372 1012 C394 990 416 950 428 912"}
SL_R={"down":"C660 932 666 968 670 1010 C706 1020 752 1014 786 996 C788 918 772 842 746 796 C722 752 664 744 612 726",
      "out":"C668 950 690 990 712 1012 C740 1020 776 1000 800 962 C786 884 760 808 718 772 C690 748 648 742 612 726"}
def shirt(l="down",r="out"):
    d=("M470 726 "+SL_L[l]+f" C424 1000 394 1090 382 1186 C450 1214 630 1216 702 1186 C692 1090 668 1004 {'656 912' if r=='out' else '654 908'} "+SL_R[r]+" C590 774 494 774 470 726Z")
    o=P(d,"url(#shirt)",4)
    s=F("M430 900 C440 940 420 1040 400 1100 L380 1190 L440 1200 C430 1100 455 990 430 900Z","#A8947A",.55,9)+F("M656 900 C640 980 690 1100 706 1190 L660 1204 C650 1100 610 990 656 900Z","#A8947A",.6,9)+F("M470 735 C500 782 585 782 612 735 L640 760 C600 830 480 830 448 760Z","#B8A488",.5,9)
    folds=[("M430 908 C424 880 428 850 440 830",6),("M656 912 C668 884 664 852 650 832",6),("M412 1120 C450 1142 490 1140 520 1128",6),("M680 1100 C646 1132 610 1134 575 1128",6),("M430 1060 C460 1078 480 1080 505 1074",4)]
    folds += [("M330 940 C350 962 385 972 412 968",5),("M344 860 C360 885 380 895 402 895",4)] if l=="down" else [("M308 950 C340 970 370 975 405 955",5),("M360 850 C370 880 395 890 420 885",4)]
    folds += [("M756 940 C734 962 700 972 674 968",5),("M740 860 C724 885 704 895 682 895",4)] if r=="down" else [("M700 940 C720 962 752 960 778 938",5)]
    for p,w in folds: s+=S(p,"#A8947A",w,.75)
    o+=clipped("csh",d,s)+S("M542 786 C546 900 544 1040 542 1196","#A8947A",4,.9)
    for y in (830,915,1000,1085): o+=f'<circle cx="558" cy="{y}" r="8" fill="#E9DDC4" stroke="{L}" stroke-width="2.5"/>'
    return o
def plaid(cid,d):
    g=''
    for k in range(-200,1400,46): g+=f'<path d="M{k} 650 L{k+150} 1260" stroke="#F6E3C8" stroke-width="7" opacity=".5"/>'
    for k in range(650,1280,44): g+=f'<path d="M280 {k} L820 {k-40}" stroke="#F6E3C8" stroke-width="6" opacity=".45"/><path d="M280 {k+16} L820 {k-24}" stroke="#2F3E57" stroke-width="10" opacity=".45"/>'
    g+=F("M300 700 L360 700 L345 1200 L300 1200Z","#3A0E0A",.4,9)
    return P(d,"url(#red)",4)+clipped(cid,d,g)
def cloth():
    random.seed(3)
    o=plaid("cw","M382 1140 C460 1166 620 1168 702 1138 L708 1196 C625 1228 460 1228 378 1196Z")
    o+=plaid("cd","M452 732 C416 742 384 756 368 774 C366 880 356 1000 348 1112 C380 1128 420 1130 452 1116 C448 996 458 872 494 752 C482 746 466 738 452 732Z")
    o+=S("M390 790 C398 890 386 1000 392 1100","#5A1611",6,.6)
    for k in range(356,450,13): o+=S(f"M{k} 1118 q{random.randint(-4,4)} 18 {random.randint(-6,6)} 34","#C5483A",5)
    return o

# ---------- mustache helper (shared between head() and Rhubarb mouth_overlay()) ----------
MUSTACHE_SVG = (
    P("M542 598 C520 588 494 596 482 614 C474 626 462 630 452 626 C466 646 494 640 514 630 C526 624 536 620 542 622 C550 620 560 624 572 630 C592 640 620 646 634 626 C624 630 612 626 604 614 C590 596 564 588 542 598Z","#E6E1D8",2.5)
    + "".join(S(f"M{540-k*8} {603+k*1.5:.0f} q-9 8 -15 {18-k}","#A9A298",1.8,.8)+S(f"M{545+k*8} {603+k*1.5:.0f} q9 8 15 {18-k}","#A9A298",1.8,.8) for k in range(9))
)

# ---------- head ----------
def head(mood="smile",blink=False):
    random.seed(11)
    o='<g transform="rotate(-3 540 640)">'
    for sx,x in ((1,392),(-1,690)):
        o+=f'<g transform="translate({x} 530) scale(.82) translate({-x} -530)">'
        o+=P(f"M{x+sx*8} 500 C{x-sx*40} 462 {x-sx*46} 540 {x-sx*14} 576 C{x+sx*2} 596 {x+sx*20} 586 {x+sx*22} 566Z","url(#skin)")
        o+=S(f"M{x-sx*8} 510 C{x-sx*24} 516 {x-sx*20} 548 {x-sx*2} 556","#9C5A38",4,.8)+'</g>'
    face="M402 470 C398 360 458 318 541 318 C626 318 684 362 682 470 C682 520 678 560 664 594 C640 650 596 690 542 692 C488 690 442 652 418 596 C404 562 402 520 402 470Z"
    o+=P(face,"url(#skin)",4)
    f=F("M682 440 C690 560 650 660 560 694 C610 640 648 560 640 440Z","#A35F3B",.45,18)+F("M400 330 H690 V420 C600 384 480 384 400 420Z","#9C5A38",.35,9)+F("M440 420 C490 380 560 385 590 400 C540 420 480 430 440 470Z","#FFE0BC",.6,18)
    o+=clipped("cf",face,f)
    lift = -12 if mood in ("o","look_up") else 0
    for d in ("M476 396 C515 386 565 386 606 396","M490 374 C520 367 560 367 592 374"): o+=S(d,"#A8643F",3.5,.55)
    o+='<ellipse cx="453" cy="558" rx="48" ry="38" fill="url(#cheek)"/><ellipse cx="632" cy="558" rx="48" ry="38" fill="url(#cheek)"/>'
    for cx,sx in ((478,1),(604,-1)):
        o+=F(f"M{cx-44} 490 C{cx-30} 455 {cx+30} 455 {cx+44} 490 C{cx+20} 470 {cx-20} 470 {cx-44} 490Z","#A8643F",.55,3)
        if blink:
            o+=S(f"M{cx-38} 496 C{cx-18} 512 {cx+18} 512 {cx+38} 495",L,6.5)
        elif mood=="happy":
            o+=S(f"M{cx-38} 502 C{cx-18} 472 {cx+18} 472 {cx+38} 501",L,8)
        else:
            k = 1.2 if mood=="o" else (1.08 if mood=="look_up" else 1.0)
            ew=f"M{cx-36} 498 C{cx-20} {498-28*k:.0f} {cx+20} {498-28*k:.0f} {cx+36} 498 C{cx+18} {498+18*k:.0f} {cx-18} {498+18*k:.0f} {cx-36} 498Z"
            o+=F(ew,"#FDF7EF")
            if mood=="look_up":
                iy, ix, r = 478, cx+2, 18
            elif mood=="think":
                iy, ix, r = 482, cx+9, 19
            else:
                iy, ix, r = 494, cx+2, (16 if mood=="o" else 19)
            o+=clipped(f"eye{cx}",ew,f'<circle cx="{ix}" cy="{iy}" r="{r}" fill="url(#iris)"/><circle cx="{ix}" cy="{iy}" r="8" fill="#170A05"/><circle cx="{ix-7}" cy="{iy-8}" r="6" fill="#fff"/><circle cx="{ix+7}" cy="{iy+7}" r="2.6" fill="#fff"/>')
            o+=S(f"M{cx-40} 499 C{cx-22} {498-30*k:.0f} {cx+22} {498-30*k:.0f} {cx+40} 497",L,7)
        o+=S(f"M{cx-24} 514 C{cx-6} 521 {cx+12} 520 {cx+27} 512",L,2.5,.6)
        o+=S(f"M{cx-26} 530 C{cx-6} 540 {cx+14} 538 {cx+30} 528","#A8643F",3,.55)
        ox=cx-sx*48
        for dy,dx in ((-6,-16),(6,-18),(17,-13)): o+=S(f"M{ox} {500+dy*.4} q{sx*dx*.5} {dy*.2} {sx*dx} {dy}","#9C5A38",2.8,.65)
    BL="M434 462 C450 432 492 428 520 446 C524 456 514 458 506 454 C482 444 456 450 434 462Z"
    BR="M648 462 C632 432 590 428 562 446 C558 456 568 458 576 454 C600 444 626 450 648 462Z"
    tilt = {"sad":14,"think":-7}.get(mood,0)
    o+=f'<g transform="translate(0 {lift-(8 if mood=="o" else 0)}) rotate({-tilt} 478 448)">'+P(BL,"#D8D2C8",2)+'</g>'
    o+=f'<g transform="translate(0 {lift-(8 if mood=="o" else 0)}) rotate({tilt if mood!="think" else -2} 605 448)">'+P(BR,"#D8D2C8",2)+'</g>'
    o+=F("M548 486 C556 530 578 556 578 572 C574 588 556 590 546 584 C560 570 548 530 548 486Z","#A8643F",.55,3)
    o+=S("M512 562 C500 574 508 590 524 588 C534 600 556 600 566 588 C582 590 590 574 578 560",L,3.5,.85)
    o+=F("M532 500 C536 530 532 555 528 566 C538 572 548 560 544 500Z","#FFE0BC",.7,3)
    o+=S("M498 562 C480 588 468 608 466 628","#A8643F",3.5,.6)+S("M588 560 C606 586 616 606 618 628","#A8643F",3.5,.6)
    if mood in ("smile","happy","look_up"):
        m="M492 622 C520 630 568 630 596 620 C586 656 566 668 542 668 C520 668 500 654 492 622Z"
        o+=P(m,"#6E251C",3)+clipped("cm",m,'<rect x="486" y="618" width="120" height="20" fill="#FBF3E4"/><ellipse cx="544" cy="668" rx="34" ry="17" fill="#D9685C"/>')
        o+=S("M512 678 C530 686 558 686 574 676","#A8643F",4,.7)
    elif mood=="o":
        o+='<ellipse cx="544" cy="646" rx="24" ry="30" fill="#6E251C" stroke="#4A2A1C" stroke-width="3.5"/><ellipse cx="544" cy="662" rx="15" ry="10" fill="#D9685C"/>'
    elif mood=="sad":
        o+=S("M512 656 C530 638 560 638 576 656",L,6)+S("M528 672 C538 667 552 667 562 672","#A8643F",4,.7)
    elif mood=="think":
        o+=S("M522 648 C540 644 560 646 580 636",L,6)+S("M528 668 C540 674 556 672 568 666","#A8643F",4,.6)
    else:
        o+=S("M510 640 C528 650 560 650 580 640",L,6)+S("M524 668 C536 674 552 674 564 668","#A8643F",4,.6)
    o+=MUSTACHE_SVG
    hair="M398 500 C376 420 384 336 448 304 C482 272 560 268 604 290 C668 304 704 368 690 494 L672 500 C672 456 668 420 650 394 C614 366 586 368 552 356 C520 380 464 374 436 398 C420 422 416 456 416 500Z"
    o+=P(hair,"#BDB8B0",4)
    h=F("M600 290 C680 320 710 400 690 500 L660 500 C668 400 650 340 600 290Z","#7E7972",.7,9)
    for _ in range(150):
        x=random.randint(398,680); y=random.randint(282,400); dx=random.randint(20,46)
        h+=S(f"M{x} {y+22} q{dx*.4:.0f} -26 {dx} -{random.randint(20,34)}",random.choice(["#F2EEE7","#DAD5CC","#8F8A82"]),2.2,.85)
    o+=clipped("ch",hair,h)+'</g>'
    o+='<g filter="url(#b3)" opacity=".55">'+S("M404 470 C403 520 410 575 432 620","#FFE7B0",6,.8)+'</g>'
    return o

# ---------- Rhubarb Lip Sync mouth overlays (A-H, X) ----------
MOUTH_VISEMES = ["A", "B", "C", "D", "E", "F", "G", "H", "X"]
def mouth_overlay(viseme="X"):
    patch = '<ellipse cx="543" cy="648" rx="64" ry="37" fill="url(#skin)"/>'
    if viseme in ("X", "A"):
        m = S("M512 644 C530 652 558 652 576 644", L, 5.5) + S("M526 668 C538 674 552 674 562 668", "#A8643F", 3.5, .6)
    elif viseme == "B":
        m = P("M504 632 C526 638 562 638 584 632 C578 652 562 658 544 658 C526 658 510 652 504 632Z", "#FBF3E4", 3) + S("M510 645 H578", "#C8B8A2", 2.5, .8)
    elif viseme == "C":
        m = P("M500 628 C524 634 564 634 588 628 C582 658 564 668 544 668 C524 668 506 658 500 628Z", "#6E251C", 3) + '<rect x="506" y="628" width="76" height="11" rx="4" fill="#FBF3E4"/><ellipse cx="544" cy="662" rx="22" ry="8" fill="#D9685C"/>'
    elif viseme == "D":
        m = P("M498 624 C524 630 564 630 590 624 C584 666 566 678 544 678 C522 678 504 666 498 624Z", "#6E251C", 3.2) + '<rect x="506" y="625" width="76" height="12" rx="4" fill="#FBF3E4"/><ellipse cx="544" cy="668" rx="26" ry="11" fill="#D9685C"/>'
    elif viseme == "E":
        m = '<ellipse cx="544" cy="649" rx="22" ry="20" fill="#6E251C" stroke="#4A2A1C" stroke-width="3.2"/><ellipse cx="544" cy="659" rx="14" ry="7" fill="#D9685C"/>'
    elif viseme == "F":
        m = '<ellipse cx="544" cy="648" rx="15" ry="15" fill="#6E251C" stroke="#4A2A1C" stroke-width="3.2"/><ellipse cx="544" cy="655" rx="9" ry="5" fill="#D9685C"/>'
    elif viseme == "G":
        m = P("M506 634 C526 638 562 638 582 634 C576 649 560 652 544 652 C528 652 512 649 506 634Z", "#FBF3E4", 3) + S("M514 654 C530 660 558 660 574 654", "#C97D64", 4.5, .85)
    else:
        m = P("M502 628 C524 634 564 634 586 628 C580 660 562 668 544 668 C526 668 508 660 502 628Z", "#6E251C", 3) + '<ellipse cx="544" cy="656" rx="22" ry="11" fill="#E07668"/>'
    return '<g transform="rotate(-3 540 640)">' + patch + m + MUSTACHE_SVG + '</g>'

# ---------- poses: (body_svg, front_svg) ----------
def cuff(side):
    if side=="R": d="M712 1012 C740 1020 776 1000 800 962 L789 912 C770 955 730 975 684 968 C692 986 700 1000 712 1012Z"; edge="M712 1012 C740 1020 776 1000 800 962"
    else: d="M372 1012 C344 1020 308 1000 284 962 L295 912 C314 955 354 975 400 968 C392 986 384 1000 372 1012Z"; edge="M372 1012 C344 1020 308 1000 284 962"
    return F(d,"url(#shirt)")+S(edge,L,4)+S("M706 992 C740 996 770 978 791 946" if side=="R" else "M378 992 C344 996 314 978 293 946",L,2,.5)

def brush(W,ang):
    x,y=W; a=math.radians(ang); d=(math.sin(a),-math.cos(a))
    p0=(x-d[0]*30+10,y-d[1]*30-30); p1=(p0[0]+d[0]*190,p0[1]+d[1]*190); p2=(p1[0]+d[0]*80,p1[1]+d[1]*80); n=(-d[1],d[0])
    o=S(f"M{p0[0]:.0f} {p0[1]:.0f}L{p1[0]:.0f} {p1[1]:.0f}",L,26)+S(f"M{p0[0]:.0f} {p0[1]:.0f}L{p1[0]:.0f} {p1[1]:.0f}","#C9914E",18)
    o+=P(f"M{p1[0]+n[0]*16:.0f} {p1[1]+n[1]*16:.0f} Q{p1[0]+d[0]*50+n[0]*30:.0f} {p1[1]+d[1]*50+n[1]*30:.0f} {p2[0]:.0f} {p2[1]:.0f} Q{p1[0]+d[0]*50-n[0]*30:.0f} {p1[1]+d[1]*50-n[1]*30:.0f} {p1[0]-n[0]*16:.0f} {p1[1]-n[1]*16:.0f}Z","#B7372B")
    return o
def paper_held():
    o='<g transform="rotate(-3 542 960)">'+P("M404 850 L682 850 L686 1066 L400 1066Z","#FBF1D8",4)
    o+=f'<text x="543" y="905" font-family="NT" font-weight="900" font-size="46" text-anchor="middle" fill="#7A2018">ประกาส</text>'
    for i,w in enumerate((200,220,190,215,150)): o+=S(f"M{543-w/2} {938+i*24} h{w}","#8A7658",7,.8)
    return o+'</g>'
def table():
    o=P("M180 1180 L910 1180 L960 1250 L130 1250Z","#A8703F",4)+P("M130 1250 L960 1250 L960 1300 L130 1300Z","#7A4A28",4)
    o+=P("M170 1300 L230 1300 L222 1760 L182 1760Z","#6E4222",4)+P("M860 1300 L920 1300 L908 1760 L868 1760Z","#6E4222",4)
    for y in (1196,1222): o+=S(f"M190 {y} H895","#8A5A30",3,.7)
    o+=P("M430 1150 L660 1150 L676 1232 L416 1232Z","#8A5A30",4)+P("M444 1158 L646 1158 L658 1220 L434 1220Z","#2F4A47",3)
    o+=S("M470 1190 q20 -26 34 0 t34 0 m20 -8 q16 20 40 -4","#F1EEDF",5,.9)
    return o

def pose(name):
    base=legs()+neck(); front=""
    if name=="wave": body=base+arm_down(True)+arm_wave()+shirt("down","out")+cloth()
    elif name=="idle": body=base+arm_down(True)+arm_down(False)+shirt("down","down")+cloth()
    elif name=="shock":
        body=base+forearm("fr",(752,985),(866,852),"open",hdir=(.25,-1))+forearm("fl",(332,985),(218,852),"open",hdir=(-.25,-1),mirror=True)+shirt("out","out")+cloth()
    elif name=="hold":
        body=base+shirt("out","out")+cloth()+paper_held()+forearm("fr",(752,975),(668,1062),"fist",hdir=(-.75,-.65))+forearm("fl",(332,975),(416,1062),"fist",hdir=(.75,-.65),mirror=True)+cuff("R")+cuff("L")
    elif name=="hold_prop":
        # Clean two-hand prop hold (NO hardcoded paper — place custom episode prop between body & front!)
        body=base+shirt("out","out")+cloth()
        front=forearm("fr",(752,975),(668,1062),"fist",hdir=(-.75,-.65))+forearm("fl",(332,975),(416,1062),"fist",hdir=(.75,-.65),mirror=True)+cuff("R")+cuff("L")
    elif name=="point_up":
        # Continuous arm & pointing index finger upward toward top cards/data
        body=base+arm_down(True)+forearm("fp",(752,980),(856,775),"point",hdir=(.12,-1))+shirt("down","out")+cloth()
    elif name=="shrug":
        # Expressive two-hand open shrug for plot twists and closing questions
        body=base+forearm("sr",(752,988),(876,928),"open",hdir=(.62,-.78))+forearm("sl",(332,988),(208,928),"open",hdir=(-.62,-.78),mirror=True)+shirt("out","out")+cloth()
    elif name=="chin":
        body=base+arm_down(True)+shirt("down","out")+cloth()
        front=forearm("fr",(748,972),(622,790),"fist",hdir=(-.55,-.84))
    elif name=="paint":
        body=base+arm_down(True)+forearm("fr",(752,985),(872,862),"fist",hdir=(.55,-.84),extra="")+shirt("down","out")+cloth()
        front=brush((872,862),42)
    elif name=="desk":
        body=base+shirt("out","out")+cloth()
        front=table()+forearm("fr",(752,975),(650,1122),"fist",hdir=(-.7,.45))+forearm("fl",(332,975),(432,1124),"fist",hdir=(.7,.45),mirror=True)+cuff("R")+cuff("L")+S("M628 1112 L580 1188",L,16)+S("M628 1112 L580 1188","#F1EEDF",9)
    return body,front

MOODS=["smile","neutral","o","sad","happy","think","look_up"]
POSES=["wave","idle","shock","hold","chin","paint","desk","point_up","shrug","hold_prop"]
