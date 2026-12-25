"""ฉากร้านชำพื้นหลัง (bokeh) — defs + background()"""
import random
random.seed(7)
L="#4A2A1C"
def P(d,fill,sw=3.5,stroke=L,extra=""):
    return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round" {extra}/>'
def S(d,color,sw=4,op=1):
    return f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{sw}" stroke-linecap="round" opacity="{op}"/>'
def F(d,color,op=1,blur=0):
    b=f' filter="url(#b{blur})"' if blur else ''
    return f'<path d="{d}" fill="{color}" opacity="{op}"{b}/>'
def clipped(cid,d,inner): return f'<clipPath id="{cid}"><path d="{d}"/></clipPath><g clip-path="url(#{cid})">{inner}</g>'

defs='''<defs>
<linearGradient id="skin" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#F0BE92"/><stop offset=".6" stop-color="#DFA172"/><stop offset="1" stop-color="#C27F55"/></linearGradient>
<linearGradient id="shirt" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#FFF9EC"/><stop offset=".62" stop-color="#EFE6D3"/><stop offset="1" stop-color="#CDBFA8"/></linearGradient>
<linearGradient id="pant" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#4E6B86"/><stop offset=".55" stop-color="#37506B"/><stop offset="1" stop-color="#24384F"/></linearGradient>
<linearGradient id="red" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#D2503F"/><stop offset="1" stop-color="#8E2A24"/></linearGradient>
<linearGradient id="wall" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5E8E8A"/><stop offset="1" stop-color="#A9BFA8"/></linearGradient>
<linearGradient id="floor" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8A5A38"/><stop offset="1" stop-color="#C39163"/></linearGradient>
<radialGradient id="sun" cx=".12" cy=".2" r=".9"><stop offset="0" stop-color="#FFE3A8" stop-opacity=".75"/><stop offset="1" stop-color="#FFE3A8" stop-opacity="0"/></radialGradient>
<radialGradient id="cheek"><stop offset="0" stop-color="#E4675A" stop-opacity=".45"/><stop offset="1" stop-color="#E4675A" stop-opacity="0"/></radialGradient>
<radialGradient id="iris" cx=".5" cy=".65" r=".65"><stop offset="0" stop-color="#9A5A2C"/><stop offset=".7" stop-color="#4A2614"/><stop offset="1" stop-color="#24120A"/></radialGradient>
<filter id="b3"><feGaussianBlur stdDeviation="3"/></filter><filter id="b9"><feGaussianBlur stdDeviation="9"/></filter>
<filter id="b18"><feGaussianBlur stdDeviation="18"/></filter><filter id="b40"><feGaussianBlur stdDeviation="40"/></filter>
<filter id="grain"><feTurbulence type="fractalNoise" baseFrequency=".75" numOctaves="2" seed="4"/><feColorMatrix type="saturate" values="0"/></filter>
</defs>'''

def background():
    o='<rect width="1080" height="1500" fill="url(#wall)"/>'
    g=''
    # window
    g+='<rect x="30" y="200" width="330" height="560" rx="12" fill="#FFF0C9"/><path d="M195 200V760M30 480H360" stroke="#7A4E2E" stroke-width="22"/><rect x="30" y="200" width="330" height="560" rx="12" fill="none" stroke="#7A4E2E" stroke-width="30"/>'
    cols=["#C9553A","#E3A63B","#5E8F5A","#E9DCC0","#7A9DB5","#B5703F"]
    for y in (380,620,860):
        x=640
        while x<1100:
            w=random.randint(50,100); h=random.randint(80,165); c=random.choice(cols)
            g+=f'<rect x="{x}" y="{y-h}" width="{w}" height="{h}" rx="{random.choice([8,24])}" fill="{c}"/><rect x="{x+8}" y="{y-h+12}" width="10" height="{h-26}" rx="5" fill="#fff" opacity=".35"/>'
            x+=w+14
        g+=f'<rect x="610" y="{y}" width="520" height="30" fill="#6E4527"/>'
    g+='<rect x="0" y="980" width="1080" height="520" fill="#94653F"/>'
    for x in range(0,1100,135): g+=f'<path d="M{x} 990V1500" stroke="#6E4527" stroke-width="10"/>'
    o+=f'<g filter="url(#b9)">{g}</g>'
    o+='<rect y="1480" width="1080" height="440" fill="url(#floor)"/>'
    for x in range(-700,1800,190): o+=S(f"M{540+(x-540)*.62:.0f} 1482L{x} 1920","#6E4527",3,.45)
    o+='<rect width="1080" height="1920" fill="url(#sun)"/>'
    for _ in range(38):
        o+=f'<circle cx="{random.randint(0,1080)}" cy="{random.randint(200,1100)}" r="{random.randint(4,15)}" fill="#FFF3CF" opacity="{random.uniform(.12,.3):.2f}" filter="url(#b3)"/>'
    return o

