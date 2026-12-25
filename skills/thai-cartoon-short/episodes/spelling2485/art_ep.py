"""ภาพประกอบเฉพาะตอน ภาสาไทย 2485"""
from art_kit import *

# ---- backgrounds
import background as _bg
add("bg_shop",_bg.defs+_bg.background())
def front():
    random.seed(5)
    o=lg("sk",[(0,"#8FC0C4"),(1,"#F4E3BC")],0,1)+R(0,0,1080,1920,"url(#sk)")
    o+=P("M0 250 L1080 190 L1080 330 L0 370Z","#9A4F34",5)
    for x in range(0,1100,54): o+=S(f"M{x} {252-x*.055:.0f} L{x-8} {368-x*.037:.0f}","#6E3220",6,.7)
    o+=R(20,350,1040,1190,"#B5804F",0,L,5)
    for x in range(20,1060,80): o+=S(f"M{x} 355V1535","#8A5A34",5,.6)
    o+=R(250,720,580,820,"#4A2A1A",8,L,8)+R(270,740,540,800,"#6B4128",4)
    for y in (900,1070,1240):
        o+=R(280,y,520,18,"#3E2415")
        x=290
        while x<780:
            w=random.randint(44,80); h=random.randint(60,120); o+=R(x,y-h,w,h,random.choice(["#C9553A","#E3A63B","#5E8F5A","#E9DCC0","#7A9DB5"]),12,L,2)+R(x+8,y-h+10,8,h-22,"#fff",4,extra='opacity=".35"'); x+=w+12
    o+=R(270,740,540,800,"#1E0F08",4,extra='opacity=".28"')
    for x in (48,862):
        o+=R(x,800,170,420,"#5E8E8A",6,L,6)
        for k in range(1,9): o+=S(f"M{x+14} {800+k*46}h142","#3F6662",9)
    o+=P("M30 640 L1050 640 L1075 700 L5 700Z","#B7472F",4)
    for x in range(5,1075,86): o+=P(f"M{x} 700 q43 52 86 0Z","#F1E3C2" if (x//86)%2 else "#B7472F",3)
    for x,y,s in ((110,1500,1.0),(960,1505,1.05),(190,1560,.85)):
        o+=f'<g transform="translate({x} {y}) scale({s})">'+P("M-100 0 C-120 -90 -90 -170 -50 -190 L-60 -225 Q0 -205 60 -225 L50 -190 C90 -170 120 -90 100 0 Q0 24 -100 0Z","#D9BE8C",5)+S("M-50 -188 Q0 -170 50 -188",L,6)+T(0,-70,"ข้าว",56,"#8A4A28")+'</g>'
    o+=lg("st",[(0,"#B98A5E"),(1,"#D6AE7E")],0,1)+R(0,1540,1080,380,"url(#st)")
    o+=S("M0 1542H1080","#7A4E2E",10)
    random.seed(9)
    for _ in range(90): o+=f'<ellipse cx="{random.randint(0,1080)}" cy="{random.randint(1575,1910)}" rx="{random.randint(4,14)}" ry="4" fill="#8A6040" opacity=".35"/>'
    return o+sunwash()
add("bg_front",front())
add("bg_table",wood())
def window_room():
    o=plain("#6E9A92","#B7B990")+R(90,430,900,760,"#BFE0E0",10,"#6E4527",30)+R(105,900,870,275,"#C9A877")+S("M105 902H975","#8A6A44",8)
    for x,w,h in ((140,150,150),(320,120,190),(720,210,170)): o+=R(x,900-h,w,h,"#8FA9A0")+P(f"M{x-14} {900-h} L{x+w/2} {900-h-60} L{x+w+14} {900-h}Z","#7E8F84",0)
    o+=S("M540 430V1190","#6E4527",22)+R(70,1190,940,44,"#8A5A34",6,L,4)+R(0,1500,1080,420,"#A8784C")
    return o
add("bg_window",window_room())

# ---- shop sign
def signboard():
    o=R(96,318,916,356,"#1E0F08",24,extra='opacity=".3"')+R(80,300,916,356,"#F6E3B6",24,"#6E3A22",18)+R(108,328,860,300,"none",14,"#B7472F",5)
    for x,y in ((128,348),(948,348),(128,608),(948,608)): o+=f'<circle cx="{x}" cy="{y}" r="9" fill="#6E3A22"/>'
    return o
add("sign",signboard(),scale=1.8)
W={"w0":("ข้าว",378,452,128),"w1":("ใหม่",700,452,128),"w2":("ใส่",262,582,106),"w3":("ใจ",458,582,106),"w4":("ทุกเม็ด",742,582,106)}
NEW={"w1":"ไหม่","w2":"ไส่","w3":"ไจ"}
for k,(s,x,y,sz) in W.items():
    add(k,T(x,y,s,sz,"#7A2318"),scale=1.8)
    if k in NEW:
        add(k+"n",T(x,y,NEW[k],sz,"#17524E"),scale=1.8)
        add(k+"r",f'<ellipse cx="{x}" cy="{y-sz*.38:.0f}" rx="{124 if k=="w1" else 90}" ry="{sz*.68:.0f}" fill="none" stroke="#E23A2A" stroke-width="11"/>',scale=1.8)
# ---- big brush (tip at 540,960)
add("bigbrush",'<g transform="translate(540 960) rotate(38)">'+P("M0 0 Q-44 40 -32 92 L32 92 Q44 40 0 0Z","#B7372B",5)+R(-36,90,72,56,"#B9B4AA",8,L,5)+R(-26,144,52,440,"#C9914E",24,L,6)
    +P("M-30 330 C-90 330 -110 390 -84 430 C-104 470 -60 520 -18 500 C10 520 60 500 60 460 L58 360 C40 320 0 330 -30 330Z","#DFA172",6)+S("M-80 384 q50 -8 82 4 M-86 434 q50 -6 84 4",("#9C5A38"),6)
    +P("M-70 470 C-60 560 -40 640 40 1500 L260 1500 C150 900 100 560 56 460Z","#DFA172",6)+'</g>',scale=1.0)

# ---- documents
def doc(extra=""):
    o='<g transform="rotate(-2 540 960)">'+R(178,452,760,1020,"#1E0F08",10,extra='opacity=".35"')+R(160,430,760,1020,"#F8EDCF",10,"#8A6B3C",5)
    o+=f'<circle cx="540" cy="525" r="44" fill="none" stroke="#6E4B22" stroke-width="7"/><path d="M516 540 L540 496 L564 540Z" fill="#6E4B22"/>'
    o+=T(540,648,"ประกาสสำนักนายกรัถมนตรี",50,INK,900,SERIF)+T(540,728,"เรื่อง การปรับปรุงตัวอักสรไทย",46,INK,900,SERIF)
    o+=S("M300 778H780","#8A6B3C",4)
    random.seed(8)
    for i in range(10): o+=S(f"M{232 if i%4 else 282} {840+i*46}h{random.randint(520,600) if i%4 else 500}","#A18C66",11,.65)
    o+=T(540,1360,"29 พรึสภาคม 2485",54,RED,900,SERIF)
    return o+extra+'</g>'
add("doc",doc(),scale=1.8)
add("stamp_cancel",f'<g transform="rotate(-14 540 960)">'+R(250,850,580,220,"none",26,"#C62B1D",22)+T(540,1005,"ยกเลิก",150,"#C62B1D")+'</g>',scale=1.5)
def datecard(top,big,y=360,color=RED):
    return card(540,y,620,230)+T(540,y-38,top,46,INK,700)+T(540,y+72,big,92,color)
add("date29",datecard("ประกาศลงวันที่","29 พ.ค. 2485"),scale=1.5)
add("date2487",datecard("ประกาศยกเลิก","2 พ.ย. 2487",360,"#17524E"),scale=1.5)
add("year2485",card(540,380,520,190)+T(540,425,"พ.ศ. 2485",100,RED),scale=1.5)
# ---- titles
add("t_old",card(540,430,940,330)+T(540,490,"ภาษาไทย",190,INK),scale=1.8)
add("t_new",card(540,430,940,330)+T(540,490,f'ภา<tspan fill="{RED}">ส</tspan>าไทย',190,INK),scale=1.8)
add("t_sub",T(540,705,"เคยต้องเขียนด้วย ส เสือ",74,"#FFF6DF",900,stroke=INK,sw=16),scale=1.5)
add("t_open",T(540,400,"เช้าวันหนึ่ง ก่อนเปิดร้าน",70,"#FFF6DF",900,stroke=INK,sw=16),scale=1.5)
add("t_hand",T(540,1380,"ลุงเขียนเองกับมือ",80,"#FFF6DF",900,stroke=INK,sw=18),scale=1.5)
# ---- letters
CONS="กขฃคฅฆงจฉชซฌญฎฏฐฑฒณดตถทธนบปผฝพฟภมยรลวศษสหฬอฮ"; CUT="ฃฅฆฌฎฏฐฑฒณศษฬ"
def tpos(i): return (45+90*(i%11)+45, 800+130*(i//11))
keep=""
for i,c in enumerate(CONS):
    x,y=tpos(i); g=R(x-41,y-58,82,116,CREAM,14,INK,5)+T(x,y+22,c,62)
    if c in CUT: add(f"cut{CUT.index(c)}",g,scale=1.5); add(f"cutr{CUT.index(c)}",R(x-41,y-58,82,116,"#D8493A",14,INK,5)+T(x,y+22,c,62,"#FFF3D6"),scale=1.5)
    else: keep+=g
add("keep",keep,scale=1.5)
add("h44",card(540,470,760,190)+T(540,505,"พยัญชนะไทย 44 ตัว",72),scale=1.5)
add("h13",card(540,470,760,190,"#B52E22")+T(540,505,"งดใช้ 13 ตัว",96,CREAM),scale=1.5)
add("h31",card(540,470,760,190,"#17524E")+T(540,505,"เหลือ 31 ตัว",96,CREAM),scale=1.5)
for i,(c,nm) in enumerate((("ศ","ศาลา"),("ษ","ฤๅษี"),("ณ","เณร"),("ฐ","ฐาน"))):
    x=300+480*(i%2); y=520+440*(i//2)
    add(f"big{i}",card(x,y,400,390)+T(x,y+66,c,230)+T(x,y+160,nm,68,RED,700),scale=1.5)
    add(f"bigx{i}",S(f"M{x-160} {y+150}L{x+160} {y-150}","#D8362A",18),scale=1.25)
add("sara_old",card(300,620,390,480)+T(300,740,"ใ",340)+T(300,820,"ไม้ม้วน",62,RED,700),scale=1.5)
add("sara_new",card(780,620,390,480,"#E4F0DC")+T(780,740,"ไ",340,"#17524E")+T(780,820,"ไม้มลาย",62,"#17524E",700),scale=1.5)
add("sara_arrow",P("M505 590 h55 v-40 l75 70 l-75 70 v-40 h-55Z","#E3A63B",7),scale=1.25)
add("sara_x",S("M140 830L460 410","#D8362A",20),scale=1.25)
add("ex",card(540,1100,760,200)+T(540,1140,"ใช้ → ไช้",110),scale=1.5)
add("ex2",card(540,1340,760,200)+T(540,1380,"ใน → ไน",110),scale=1.5)
add("r_head",T(540,390,"เหตุผลในประกาศ",88,"#FFF6DF",900,stroke=INK,sw=18),scale=1.5)
for i,s in enumerate(("สะกดกระทัดรัด","เรียนง่าย","แพร่หลายมากขึ้น")):
    add(f"r{i}",card(540,560+i*185,780,150)+T(540,590+i*185,s,72,["#B52E22","#17524E","#8A5A12"][i]),scale=1.5)
# ---- japan
add("hedge",card(540,330,600,130,"#F6D98A")+T(540,352,"มีคำอธิบายว่า",62),scale=1.5)
def soldier():
    g=P("M-34 -250 C-40 -290 40 -290 34 -250 L52 -244 L-52 -244Z","#46503A",0)+f'<circle cx="0" cy="-228" r="30" fill="#3C4632"/>'
    g+=P("M-46 -196 C-20 -210 20 -210 46 -196 L56 -70 L34 -68 L40 90 L8 90 L0 -20 L-8 90 L-40 90 L-34 -68 L-56 -70Z","#46503A",0)+S("M30 -250 L58 -90","#343D2C",12)
    return g
add("army",''.join(f'<g transform="translate({80+i*190} 1085)">{soldier()}</g>' for i in range(8)),w=1600,h=1200,scale=1.25)
add("winframe",S("M540 430V1190","#6E4527",22)+R(90,430,900,760,"none",10,"#6E4527",30)+R(70,1190,940,44,"#8A5A34",6,L,4))
add("board",R(150,420,780,640,"#6E4527",18,L,6)+R(175,445,730,590,"#2F4A47",6)+T(540,560,"วิชาภาษาญี่ปุ่น",62,"#F1EEDF",700)+T(540,740,"あ い う え お",92,"#F1EEDF",700)+T(540,890,"か き く け こ",92,"#F1EEDF",700),scale=1.5)
add("hard",f'<g transform="rotate(-6 540 1160)">'+card(540,1160,700,170,"#FFF3D6")+T(540,1188,"“ภาษาไทยยาก”",82,RED)+'</g>',scale=1.5)
# ---- slate close-up
add("slate",R(92,492,920,760,"#1E0F08",30,extra='opacity=".35"')+R(70,470,920,760,"#9A6432",30,L,8)+R(112,512,836,676,"#2F4A47",10,L,4),scale=1.5)
for i,(s,y) in enumerate((("ไหม่",660),("ไส่",850),("ไจ",1040))):
    add(f"chalk{i}",T(540,y+30,s,150,"#F4F1E2",700),scale=1.5)
add("t_learn",T(540,390,"หัดเขียนใหม่ ทีละคำ",78,"#FFF6DF",900,stroke=INK,sw=16),scale=1.5)
# ---- calendar
def calpage(y):
    return R(236,556,628,620,"#1E0F08",24,extra='opacity=".3"')+R(220,540,628,620,"#FFF8E8",24,INK,7)+R(220,540,628,150,"#B52E22",24,INK,7)+T(534,645,"พุทธศักราช",66,CREAM)+T(534,980,str(y),230,INK)+''.join(f'<circle cx="{x}" cy="540" r="20" fill="#C9C2B2" stroke="{INK}" stroke-width="6"/>' for x in (330,534,738))
for y in (2485,2486,2487): add(f"cal{y}",calpage(y),scale=1.25)
add("t_2y",card(540,1330,560,150)+T(540,1358,"ใช้ราว 2 ปีเศษ",70),scale=1.5)
add("t_gov",T(540,390,"รัฐบาลเปลี่ยน",92,"#FFF6DF",900,stroke=INK,sw=18),scale=1.5)
add("t_again",T(540,790,"ทาป้ายอีกรอบ",82,"#FFF6DF",900,stroke=INK,sw=18),scale=1.5)
# ---- question
add("q",card(540,440,960,390)+T(540,390,"ภาษาไทยตัวไหน",100,INK)+T(540,520,"ที่คุณเขียนผิดบ่อยสุด?",82,RED),scale=1.8)

render_assets()
