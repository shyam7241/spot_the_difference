import numpy as np, math, random, wave, subprocess, sys, os
from functools import lru_cache
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageColor

W, H, FPS = 1920, 1080, 30
PW, PH = 900, 600
OUT = os.path.expanduser("~/Documents/spot_the_difference")
SR = 44100
RGB = ImageColor.getrgb

FP = "/System/Library/Fonts/Avenir Next.ttc"
def _idx(*names):
    for want in names:
        for i in range(24):
            try: f = ImageFont.truetype(FP, 20, index=i)
            except Exception: break
            if want == f.getname()[1]: return i
    return 0
FIDX = {"heavy": _idx("Heavy", "Bold"), "bold": _idx("Demi Bold", "Bold"), "reg": _idx("Medium", "Regular")}
@lru_cache(None)
def F(kind, size): return ImageFont.truetype(FP, int(size), index=FIDX[kind])
def fit(d, text, kind, size, maxw):
    while d.textlength(text, font=F(kind, size)) > maxw and size > 10: size -= 2
    return F(kind, size)

class Cv:
    def __init__(s, S=2):
        s.S = S; s.img = Image.new("RGB", (PW*S, PH*S)); s.d = ImageDraw.Draw(s.img)
    def grad(s, top, bot, y0=0, y1=PH):
        h = int((y1-y0)*s.S); t = np.linspace(0, 1, h)[:, None, None]
        a = np.array(RGB(top))[None, None, :]; b = np.array(RGB(bot))[None, None, :]
        arr = (a + (b-a)*t) * np.ones((1, PW*s.S, 1))
        s.img.paste(Image.fromarray(arr.astype("uint8")), (0, int(y0*s.S)))
    def ell(s, cx, cy, rx, ry, fill, outline=None, w=0):
        S = s.S; s.d.ellipse(((cx-rx)*S, (cy-ry)*S, (cx+rx)*S, (cy+ry)*S), fill=fill, outline=outline, width=int(w*S))
    def rect(s, x0, y0, x1, y1, fill, r=0):
        S = s.S
        if r: s.d.rounded_rectangle((x0*S, y0*S, x1*S, y1*S), radius=r*S, fill=fill)
        else: s.d.rectangle((x0*S, y0*S, x1*S, y1*S), fill=fill)
    def poly(s, pts, fill): s.d.polygon([(x*s.S, y*s.S) for x, y in pts], fill=fill)
    def line(s, pts, fill, w): s.d.line([(x*s.S, y*s.S) for x, y in pts], fill=fill, width=int(w*s.S), joint="curve")
    def out(s): return s.img.resize((PW, PH), Image.LANCZOS)

def cloud(c, cx, cy, k=1.0, col="#FFFFFF"):
    for dx, dy, rx, ry in ((0,0,60,30),(-45,10,40,22),(50,10,45,24),(12,-18,38,28)):
        c.ell(cx+dx*k, cy+dy*k, rx*k, ry*k, col)

def pine(c, cx, cy, h=130):
    c.rect(cx-8, cy-int(h*0.32), cx+8, cy, "#7A5A2B")
    for fw, fdy in ((h*0.62,0),(h*0.48,h*0.22),(h*0.34,h*0.42),(h*0.21,h*0.58)):
        c.poly([(cx-fw, cy-fdy),(cx, cy-fdy-h*0.3),(cx+fw, cy-fdy)], "#2D7A3E")

def palm(c, cx, cy):
    c.line([(cx,cy),(cx-14,cy-90),(cx-4,cy-160)], "#A07840", 12)
    for ang in (-1.1,-0.5,0.1,0.7,1.3,-1.6):
        ex = cx+math.sin(ang)*72; ey = cy-160-math.cos(ang)*48
        c.line([(cx-2,cy-158),(ex,ey)], "#2D7A2A", 9); c.ell(ex,ey,10,6,"#2D7A2A")

# ============================================================ SCENES – BEGINNER (3 diffs)

def scene_country(b):
    c = Cv(); rnd = random.Random(3)
    c.grad("#4FB0F2","#E2F6FF",0,440)
    for r,a in ((84,"#F3F9FF"),(66,"#FFF3B0")): c.ell(770,95,r,r,a)
    c.ell(770,95,48,48,"#FFC72C")
    cloud(c,140,110,1.0); cloud(c,650,235,0.7)
    if not b: cloud(c,500,170,1.1)
    c.ell(220,480,440,160,"#8ED081"); c.ell(720,490,390,140,"#79C46E")
    c.rect(0,440,900,600,"#5DB85A")
    c.poly([(415,440),(455,440),(540,600),(330,600)],"#E8D3A2")
    for x in list(range(0,300,40))+list(range(620,900,40)): c.rect(x+6,465,x+20,530,"#FFFFFF",4)
    c.rect(0,485,300,495,"#F2F2F2"); c.rect(0,510,300,520,"#F2F2F2")
    c.rect(620,485,900,495,"#F2F2F2"); c.rect(620,510,900,520,"#F2F2F2")
    c.rect(330,300,540,440,"#F8E6C4"); c.rect(480,235,512,290,"#9C4A3C")
    c.poly([(308,308),(435,212),(562,308)],"#C0392B"); c.poly([(335,304),(435,232),(535,304)],"#D64A39")
    for sx in (355,470):
        c.rect(sx,340,sx+46,386,"#FFFFFF",4); c.rect(sx+4,344,sx+42,382,"#9AD8F5",3)
        c.rect(sx+22,344,sx+25,382,"#FFFFFF"); c.rect(sx+4,362,sx+42,365,"#FFFFFF")
    c.rect(415,368,455,440,"#8D5524" if not b else "#2E86DE",6); c.ell(446,408,4,4,"#FFD54A")
    c.rect(95,335,122,445,"#8B5A2B")
    for dx,dy,rx,ry in ((108,305,72,66),(66,340,46,40),(152,342,46,40)): c.ell(dx,dy,rx,ry,"#2E9E4F")
    c.rect(758,345,784,455,"#8B5A2B")
    can = "#2E9E4F" if not b else "#F2994A"
    for dx,dy,rx,ry in ((771,320,74,68),(728,352,44,38),(814,354,44,38)): c.ell(dx,dy,rx,ry,can)
    c.ell(752,298,30,24,"#43B866" if not b else "#F7B267")
    for _ in range(40):
        x,y = rnd.randint(10,890),rnd.randint(535,592)
        col = rnd.choice(["#FF6B9D","#FFD93D","#FFFFFF","#C77DFF"])
        if 330<x<560 and y<600: continue
        c.ell(x,y,6,6,col); c.ell(x,y,2.5,2.5,"#FFB703")
    return c.out(), [(500,170,78),(435,405,50),(770,320,100)]

def scene_beach(b):
    c = Cv()
    c.grad("#5EC8F0","#C8EEFF",0,310)
    c.grad("#F4E4A8","#E8D080",310,490)
    c.grad("#1E9BD7","#0A5F9A",490,600)
    c.ell(770,95,54,54,"#FFF3A0"); c.ell(770,95,44,44,"#FFD93D")
    cloud(c,180,100,0.9)
    if not b: cloud(c,520,165,0.8)                          # DIFF 1 missing cloud
    for wy in (500,516,532): c.ell(450,wy,440,7,"#FFFFFF")
    palm(c,110,470)
    uc = "#FF4757" if not b else "#2ED573"                  # DIFF 2 umbrella color
    for ang in range(-6,7):
        a = ang*math.pi/12
        c.line([(450,330),(450+int(math.sin(a)*88),330-int(math.cos(a)*38))],uc,10)
    c.ell(450,318,88,10,uc); c.rect(447,330,453,470,"#F5DEB3")
    bc = "#FF6B6B" if not b else "#6B6BFF"                  # DIFF 3 ball color
    c.ell(650,448,34,34,bc)
    for i in range(4):
        a = i*math.pi/2
        c.ell(650+int(math.cos(a)*18),448+int(math.sin(a)*18),10,10,"#FFFFFF" if i%2==0 else bc)
    c.rect(560,448,596,478,"#FFD93D",4); c.rect(560,448,596,458,"#FFC72C",4)
    c.line([(560,448),(578,434),(596,448)],"#FFC72C",5)
    return c.out(), [(520,165,70),(450,335,88),(650,448,46)]

def scene_playground(b):
    c = Cv()
    c.grad("#87CEEB","#C5E8FA",0,390)
    c.rect(0,390,900,600,"#5DB85A"); c.ell(450,390,460,80,"#6DC56A")
    c.rect(385,455,515,600,"#D4B896",6)
    c.rect(680,440,820,460,"#8B6914"); c.rect(690,460,710,502,"#8B6914"); c.rect(800,460,820,502,"#8B6914")
    c.rect(680,482,820,502,"#A0792B")
    c.line([(80,205),(280,205)],"#777777",8)
    c.line([(80,205),(60,420)],"#777777",8); c.line([(60,420),(110,420)],"#777777",8)
    c.line([(280,205),(300,420)],"#777777",8); c.line([(300,420),(250,420)],"#777777",8)
    c.line([(128,205),(128,322)],"#555555",5); c.line([(158,205),(158,322)],"#555555",5)
    c.rect(116,322,170,344,"#C07820",4)
    c.line([(218,205),(218,322)],"#555555",5); c.line([(248,205),(248,322)],"#555555",5)
    if not b: c.rect(206,322,260,344,"#C07820",4)           # DIFF 1 missing swing seat
    sc = "#FFD93D" if not b else "#FF8A3D"                  # DIFF 2 slide color
    c.poly([(500,235),(560,235),(618,425),(538,425)],sc)
    c.rect(500,205,560,242,sc,6)
    c.line([(498,235),(498,425)],"#BBBBBB",8); c.line([(618,425),(618,480)],"#BBBBBB",8)
    tc = "#2D8A3E" if not b else "#FF7043"                  # DIFF 3 tree top color
    c.rect(755,305,785,452,"#8B5A2B")
    for dx,dy,rx,ry in ((770,275,80,70),(725,314,50,44),(815,316,50,44)): c.ell(dx,dy,rx,ry,tc)
    return c.out(), [(233,333,56),(558,320,90),(770,285,95)]

def scene_farm(b):
    c = Cv()
    c.grad("#78C8F0","#D0EEFF",0,355)
    c.rect(0,355,900,600,"#5DB85A"); c.ell(450,355,480,80,"#6DC56A")
    c.ell(820,90,50,50,"#FFF3A0"); c.ell(820,90,40,40,"#FFD93D")
    n_rays = 8 if not b else 6                              # DIFF 1 ray count
    for i in range(n_rays):
        a = i*2*math.pi/n_rays
        c.line([(820+int(math.cos(a)*44),90+int(math.sin(a)*44)),(820+int(math.cos(a)*60),90+int(math.sin(a)*60))],"#FFD93D",5)
    c.rect(300,225,580,420,"#C0392B")
    c.poly([(278,225),(440,105),(602,225)],"#8B2222"); c.poly([(300,225),(440,120),(580,225)],"#A83228")
    c.rect(380,305,500,420,"#5A1A0A")
    c.rect(382,307,438,360,"#6B1A0A"); c.rect(442,307,498,360,"#6B1A0A")
    c.rect(410,307,414,420,"#5A1A0A"); c.rect(382,362,498,367,"#5A1A0A")
    for wx in (315,530): c.rect(wx,250,wx+42,292,"#9AD8F5",4)
    for fx in range(0,300,44): c.rect(fx+4,372,fx+16,442,"#F5F5F5"); c.rect(fx,372,fx+48,382,"#F5F5F5"); c.rect(fx,390,fx+48,397,"#F5F5F5")
    for fx in range(580,900,44): c.rect(fx+4,372,fx+16,442,"#F5F5F5"); c.rect(fx,372,min(fx+48,900),382,"#F5F5F5"); c.rect(fx,390,min(fx+48,900),397,"#F5F5F5")
    hc = "#D4A820" if not b else "#8B6914"                  # DIFF 2 hay color
    c.ell(170,428,60,42,hc); c.ell(170,428,52,34,hc)
    for hy in (410,428,445): c.line([(116,hy),(224,hy)],"#C49A18" if not b else "#7A5A10",4)
    c.ell(760,420,55,38,hc); c.ell(760,420,46,30,hc)
    if not b: cloud(c,160,138,0.9)                         # DIFF 3 missing cloud
    cloud(c,640,115,1.0)
    return c.out(), [(820,90,66),(170,425,70),(160,138,75)]

def scene_kitchen(b):
    c = Cv()
    c.rect(0,0,900,600,"#F5E6C8")
    for cx2 in (0,195,390,585,700):
        c.rect(cx2,52,cx2+188,238,"#7A5230",6); c.rect(cx2+8,60,cx2+180,230,"#8B6240",4)
        c.ell(cx2+94,148,10,10,"#C8A464")
    c.rect(0,392,700,492,"#7A5230",4); c.rect(0,492,700,512,"#9E8060"); c.rect(0,512,700,600,"#7A5230")
    for cx2 in (0,160,320,480): c.rect(cx2,392,cx2+152,492,"#8B6240",4); c.ell(cx2+76,440,10,10,"#C8A464")
    c.rect(0,322,240,512,"#C0C0C0",6)
    for bx2,by2 in ((60,355),(160,355),(60,428),(160,428)): c.ell(bx2,by2,30,30,"#888888"); c.ell(bx2,by2,18,18,"#444444")
    pc = "#FF4757" if not b else "#2E86DE"                  # DIFF 1 pot color
    c.ell(100,292,60,20,"#555555"); c.rect(50,252,150,330,pc,8); c.rect(45,232,155,258,pc,10)
    c.line([(20,272),(50,267)],"#888888",8); c.line([(150,267),(180,272)],"#888888",8)
    c.rect(728,52,868,278,"#9AD8F5",8); c.rect(736,60,860,270,"#7BC4E8",6)
    c.line([(798,60),(798,270)],"#FFFFFF",6); c.line([(736,165),(860,165)],"#FFFFFF",6)
    if not b:                                               # DIFF 2 missing apple
        c.ell(400,497,28,30,"#E03030"); c.ell(400,492,20,24,"#C82828")
        c.line([(400,468),(404,456)],"#4A7A20",5)
    clc = "#FFD93D" if not b else "#FF4757"                 # DIFF 3 clock color
    c.ell(820,152,44,44,"#F5F5F5"); c.ell(820,152,44,44,None,clc,6)
    c.ell(820,152,4,4,"#333333")
    c.line([(820,152),(820,120)],"#333333",5); c.line([(820,152),(843,165)],"#333333",4)
    return c.out(), [(100,275,70),(400,490,42),(820,152,56)]

# ============================================================ SCENES – INTERMEDIATE (4 diffs)

def scene_sea(b):
    c = Cv(); S = c.S
    c.grad("#22A9E6","#04243F")
    ov = Image.new("RGBA",c.img.size,(0,0,0,0)); od = ImageDraw.Draw(ov)
    for x,w in ((60,70),(260,90),(520,70),(760,90)):
        od.polygon([(x*S,0),((x+w)*S,0),((x+w-150)*S,560*S),((x-190)*S,560*S)],fill=(255,255,255,22))
    c.img.paste(ov,(0,0),ov)
    c.ell(450,650,640,140,"#E9CF93"); c.ell(120,610,300,70,"#D9BC7C"); c.ell(820,615,260,60,"#D9BC7C")
    c.ell(40,565,70,45,"#5C6B73"); c.ell(95,575,45,28,"#74848C"); c.ell(860,570,60,36,"#5C6B73")
    for x,h,col,ph in ((60,200,"#1FBF75",0),(100,150,"#17A862",1.5),(820,220,"#1FBF75",2.2),(865,160,"#17A862",0.7),(440,130,"#1FBF75",3)):
        pts = [(x+math.sin(i*0.7+ph)*16,560-i*h//12) for i in range(13)]; c.line(pts,col,14)
    for x in (560,600):
        for ang in (-0.6,0,0.6):
            ex,ey = x+int(math.sin(ang)*60),560-int(math.cos(ang)*70)
            c.line([(x,560),(ex,ey)],"#FF6B8B",9); c.ell(ex,ey,9,9,"#FF93AB")
    c.ell(450,250,40,34,"#F7A8D8"); c.rect(410,250,490,262,"#F7A8D8")
    for i in range(5): c.line([(418+i*16,262),(414+i*16+(i%2)*8,300),(420+i*16,330)],"#F7A8D8",5)
    c.ell(437,244,5,5,"#10162F"); c.ell(463,244,5,5,"#10162F")
    def fish(cx,cy,s,body,fin,dr):
        c.poly([(cx-dr*30*s,cy),(cx-dr*64*s,cy-24*s),(cx-dr*64*s,cy+24*s)],fin)
        c.poly([(cx-dr*10*s,cy-18*s),(cx+dr*8*s,cy-40*s),(cx+dr*22*s,cy-16*s)],fin)
        c.ell(cx,cy,42*s,24*s,body); c.ell(cx+dr*24*s,cy-6*s,7*s,7*s,"#FFFFFF"); c.ell(cx+dr*26*s,cy-6*s,3.4*s,3.4*s,"#10162F")
    fish(300,200,1.2,"#FF8A3D" if not b else "#9B5DE5","#FFC15E" if not b else "#C9A7FF",1)
    fish(700,320,1.5,"#2EC4A0","#8FF0D4",-1 if not b else 1)
    for x,y,s in ((130,320,0.7),(180,360,0.6),(95,375,0.55)): fish(x,y,s,"#FFD93D","#FFF1A0",1)
    fish(560,450,0.8,"#EF476F","#FF9AB0",-1)
    if not b:
        for bx,by,r in ((600,170,16),(630,135,11),(585,120,8)): c.ell(bx,by,r,r,"#BFE9FF","#FFFFFF",3)
    for bx,by,r in ((480,90,10),(505,60,7),(160,120,12),(180,80,8),(820,150,10),(845,110,7)):
        c.ell(bx,by,r,r,"#BFE9FF","#FFFFFF",3)
    if not b:
        pts2 = []
        for i in range(10):
            r = 38 if i%2==0 else 16; a = -math.pi/2+i*math.pi/5
            pts2.append((200+r*math.cos(a),538+r*math.sin(a)))
        c.poly(pts2,"#FF7043"); c.ell(200,538,6,6,"#FFAB91")
    c.rect(655,498,785,558,"#8D5524",8); c.rect(655,475,785,515,"#A66A2E",20)
    c.rect(655,505,785,518,"#FFC72C"); c.rect(710,495,730,530,"#FFC72C",4); c.ell(720,515,4,4,"#5A3A12")
    return c.out(), [(300,200,78),(200,538,56),(606,142,64),(700,320,105)]

def scene_forest(b):
    c = Cv()
    c.grad("#6BAED6","#C7E9C0",0,360)
    c.grad("#8FBC8F","#5A9A5A",360,500); c.rect(0,480,900,600,"#4A7A2A")
    c.ell(450,480,460,90,"#5DA050")
    for tx,ty,th in ((50,420,160),(140,400,190),(230,430,150),(640,410,180),(740,395,200),(840,420,155)):
        pine(c,tx,ty,th)
    rc = "#4A90D9" if not b else "#2ECC71"                  # DIFF 3 river color
    c.line([(300,490),(340,525),(370,565),(345,600)],rc,24)
    c.line([(370,490),(410,535),(430,582),(415,600)],rc,24)
    mc = "#E03030" if not b else "#FF8A00"                  # DIFF 1 mushroom color
    for mx,my in ((480,462),(512,470),(534,458)):
        c.ell(mx,my,22,13,mc); c.rect(mx-8,my,mx+8,my+28,"#F5EED0")
        for dx in (-12,0,12): c.ell(mx+dx,my-4,5,4,"#FFFFFF")
    if not b:                                               # DIFF 2 missing deer
        dx2,dy2 = 595,395
        c.ell(dx2,dy2,25,18,"#D2691E"); c.ell(dx2+28,dy2-18,16,14,"#D2691E")
        c.line([(dx2+22,dy2-26),(dx2+16,dy2-50),(dx2+10,dy2-62)],"#8B4513",5)
        c.line([(dx2+22,dy2-26),(dx2+28,dy2-50),(dx2+34,dy2-62)],"#8B4513",5)
        c.ell(dx2+36,dy2-20,5,4,"#0A0A0A")
    dr4 = 1 if not b else -1                               # DIFF 4 bird direction
    bx4,by4 = 390,220
    c.line([(bx4,by4),(bx4+dr4*22,by4-10),(bx4+dr4*44,by4)],  "#555555",5)
    c.ell(bx4+dr4*44,by4-2,8,6,"#FFD93D"); c.ell(bx4+dr4*44+dr4*8,by4-2,4,3,"#333333")
    return c.out(), [(504,460,60),(600,398,55),(348,530,55),(390,218,50)]

def scene_park(b):
    c = Cv()
    c.grad("#87CEEB","#D0EEFF",0,305)
    c.rect(0,305,900,600,"#5DB85A"); c.ell(450,305,480,80,"#6DC56A")
    c.rect(382,305,518,600,"#D4C8A8")
    c.rect(100,242,130,402,"#7A5A2B")
    for dx,dy,rx,ry in ((115,212,90,80),(68,257,55,48),(163,260,55,48)): c.ell(dx,dy,rx,ry,"#2D8A3E")
    c.rect(758,232,788,402,"#7A5A2B")
    for dx,dy,rx,ry in ((773,200,90,80),(728,245,55,48),(818,247,55,48)): c.ell(dx,dy,rx,ry,"#2D8A3E")
    bc2 = "#7A5230" if not b else "#2E86DE"                # DIFF 1 bench color
    c.rect(230,390,360,410,bc2); c.rect(235,362,355,382,bc2)
    c.rect(238,382,258,432,bc2); c.rect(332,382,352,432,bc2)
    c.ell(450,492,80,24,"#7EC8E3"); c.ell(450,492,68,18,"#9BD6EB")
    fh = 90 if not b else 55                               # DIFF 2 fountain height
    for fa in (-0.5,0,0.5):
        c.line([(450,492),(450+int(math.sin(fa)*28),492-fh)],"#9BD6EB",7)
        c.ell(450+int(math.sin(fa)*28),492-fh,8,8,"#BFE8FF")
    c.ell(450,492,16,16,"#5AAABB")
    c.rect(596,322,606,480,"#888888")
    c.line([(601,322),(640,292),(650,322)],"#888888",7)
    lc2 = "#FFE9A8" if not b else "#555555"                # DIFF 3 lamp on/off
    c.ell(650,304,20,16,lc2)
    for dk_x,dk_y in ((580,512),(620,527)):
        c.ell(dk_x,dk_y,22,16,"#FFD93D"); c.ell(dk_x+18,dk_y-10,12,10,"#FFD93D")
        c.ell(dk_x+24,dk_y-10,5,4,"#FF8A00"); c.ell(dk_x+28,dk_y-12,4,3,"#333333")
    if not b:                                              # DIFF 4 extra duck
        c.ell(662,520,22,16,"#FFD93D"); c.ell(680,510,12,10,"#FFD93D")
        c.ell(686,510,5,4,"#FF8A00"); c.ell(690,508,4,3,"#333333")
    return c.out(), [(295,392,65),(450,462,85),(650,304,42),(673,517,42)]

def scene_market(b):
    c = Cv()
    c.rect(0,0,900,600,"#F0E6D0"); c.rect(0,490,900,600,"#C8B890")
    for gx in range(0,900,60):
        for gy in range(495,600,30): c.rect(gx,gy,gx+56,gy+26,"#B8A880",3)
    ac1 = "#FF4757" if not b else "#9B59B6"                # DIFF 1 awning color
    c.rect(40,222,398,490,"#F5F0E8",8)
    c.poly([(20,222),(418,222),(378,172),(60,172)],ac1)
    for strip in range(60,400,48): c.poly([(strip,222),(strip+24,222),(strip+20,172),(strip-4,172)],"#FFFFFF")
    for fx,fy,fc in ((90,402,"#E03030"),(132,397,"#E03030"),(172,407,"#FF8A00"),(212,400,"#FFD93D"),(252,402,"#2ED573")):
        c.ell(fx,fy,22,22,fc)
    if not b:                                              # DIFF 2 missing price sign
        c.rect(295,352,378,402,"#FFFDE7",6); c.ell(336,352,42,20,"#FFFDE7")
        c.line([(336,402),(336,432)],"#888888",4)
    c.rect(502,222,858,490,"#F5F0E8",8)
    c.poly([(482,222),(878,222),(838,172),(522,172)],"#2EC4B6")
    for strip in range(522,870,48): c.poly([(strip,222),(strip+24,222),(strip+20,172),(strip-4,172)],"#FFFFFF")
    for fx,fy,fc in ((552,402,"#E03030"),(592,392,"#FFD93D"),(632,407,"#FF8A00"),(672,397,"#9B59B6"),(712,402,"#E03030")):
        c.ell(fx,fy,22,22,fc)
    bal_c = "#FF4757" if not b else "#2ED573"              # DIFF 3 balloon color
    c.ell(450,182,28,36,bal_c); c.line([(450,218),(450,422)],"#888888",3)
    c.poly([(436,218),(450,232),(464,218)],bal_c)
    for lx in range(50,852,60):
        lc3 = ("#FFD93D","#FF8A00","#FF4757","#2ED573","#38BDF8")[lx//60%5] if not b else "#555555"
        c.ell(lx,157,10,10,lc3)
        if lx<800: c.line([(lx,157),(lx+60,157)],"#888888",3)
    return c.out(), [(335,375,56),(450,182,52),(230,400,56),(450,157,82)]

def scene_library(b):
    c = Cv(); c.rect(0,0,900,600,"#F5EFE4")
    for sy in (82,222,362):
        c.rect(50,sy+118,500,sy+138,"#7A5230"); c.rect(50,sy,70,sy+138,"#7A5230"); c.rect(480,sy,500,sy+138,"#7A5230")
    for bx,by,bw,bh,bcol in ((90,92,25,108,"#E03030"),(118,92,20,113,"#2E86DE"),(140,97,28,106,"#27AE60"),(172,90,22,116,"#FF8A00"),(196,92,25,108,"#9B59B6"),(224,94,24,110,"#2EC4B6"),(252,92,30,108,"#E03030")):
        c.rect(bx,by,bx+bw,by+bh,bcol,3); c.rect(bx+4,by+5,bx+bw-4,by+bh-5,"#FFFFFF")
    bc_t = "#FFD93D" if not b else "#2E86DE"               # DIFF 1 book color
    for bx,by,bw,bh,bcol in ((90,232,26,106,"#2EC4B6"),(118,230,20,110,"#FF4757"),(140,234,30,104,"#FF8A00"),(174,230,24,113,bc_t),(200,232,26,106,"#27AE60"),(228,234,24,108,"#9B59B6")):
        c.rect(bx,by,bx+bw,by+bh,bcol,3); c.rect(bx+4,by+5,bx+bw-4,by+bh-5,"#FFFFFF")
    c.rect(50,480,850,510,"#7A5230",4); c.rect(50,510,100,600,"#6B4A25"); c.rect(800,510,850,600,"#6B4A25")
    c.rect(698,402,712,510,"#888888")
    c.line([(705,402),(678,362)],"#888888",7)
    c.poly([(658,362),(698,362),(692,392),(664,392)],"#555555")
    if not b:                                              # DIFF 2 lamp on
        c.ell(678,372,28,20,"#FFE9A8"); c.ell(678,392,40,12,"#FFF5C0")
    if not b:                                              # DIFF 3 missing plant
        c.rect(820,442,860,510,"#8B6914",4); c.rect(825,392,855,445,"#7A5A14",6)
        for pa in (-0.6,0,0.6,-1.0,1.0):
            px2=840+int(math.sin(pa)*50); py2=420-int(math.cos(pa)*40)
            c.line([(840,420),(px2,py2)],"#2D8A3E",10); c.ell(px2,py2,15,10,"#2D8A3E")
    cat_c = "#FF8A00" if not b else "#888888"              # DIFF 4 cat color
    cx4,cy4 = 400,382
    c.ell(cx4,cy4,32,22,cat_c); c.ell(cx4+28,cy4-14,18,15,cat_c)
    c.poly([(cx4+16,cy4-26),(cx4+22,cy4-42),(cx4+30,cy4-28)],cat_c)
    c.poly([(cx4+34,cy4-26),(cx4+38,cy4-42),(cx4+46,cy4-28)],cat_c)
    c.ell(cx4+30,cy4-14,5,4,"#10162F"); c.ell(cx4+42,cy4-14,5,4,"#10162F")
    c.line([(cx4-20,cy4),(cx4-60,cy4-5)],"#555555",3)
    return c.out(), [(187,274,44),(678,374,46),(840,460,50),(416,376,50)]

# ============================================================ SCENES – EXPERT (5 diffs)

def scene_city(b):
    c = Cv(); rnd = random.Random(7)
    c.grad("#0A0E2E","#55307A",0,520)
    for _ in range(80):
        x,y = rnd.randint(8,892),rnd.randint(8,280); r = rnd.choice([1,1.4,2,2.4])
        c.ell(x,y,r,r,rnd.choice(["#FFFFFF","#CFD8FF","#FFE9C7"]))
    if not b: c.poly([(250,62),(255,76),(269,80),(255,84),(250,98),(245,84),(231,80),(245,76)],"#FFFFFF")
    c.ell(730,110,52,52,"#F4F1DE"); c.ell(712,98,11,11,"#D8D4BC"); c.ell(738,84,6,6,"#D8D4BC")
    if not b: c.ell(750,130,8,8,"#D8D4BC")
    blds,x = [],0
    while x<900:
        w=rnd.randint(72,112); h=rnd.randint(170,350); col=rnd.choice(["#141A44","#1A2150","#101638","#1D2457"])
        wins=[]
        for wy in range(520-h+20,490,32):
            for wx in range(x+10,x+w-20,24): wins.append((wx,wy,rnd.random()<0.5))
        blds.append((x,w,h,col,wins)); x+=w+rnd.randint(0,6)
    target=next(wd for wd in blds[3][4] if wd[2])
    tall=max(blds,key=lambda t:t[2])
    for x,w,h,col,wins in blds:
        c.rect(x,520-h,x+w,520,col)
        for wx,wy,lit in wins:
            on=lit and not((wx,wy)==target[:2] and b)
            c.rect(wx,wy,wx+12,wy+17,"#FFD66B" if on else "#1C2350")
    ax=tall[0]+tall[1]//2
    c.line([(ax,520-tall[2]),(ax,520-tall[2]-45)],"#8892B0",3)
    c.ell(ax,520-tall[2]-47,6,6,"#FF3B3B" if not b else "#3BFF7A")
    c.rect(0,520,900,600,"#12122A"); c.rect(0,520,900,526,"#2A2A52")
    for x in range(20,900,90): c.rect(x,565,x+45,570,"#E8E8F0")
    for x in (150,520,820): c.rect(x,440,x+5,520,"#6B7399"); c.ell(x+2,440,10,8,"#FFE9A8")
    cc = "#E63946" if not b else "#2EC4B6"
    c.rect(300,540,380,572,cc,10); c.rect(315,522,368,548,cc,10); c.rect(322,528,340,545,"#BFE9FF",3); c.rect(344,528,362,545,"#BFE9FF",3)
    c.ell(322,574,11,11,"#0A0A14"); c.ell(358,574,11,11,"#0A0A14"); c.ell(380,553,4,4,"#FFF3A0")
    c.rect(620,542,700,574,"#FFC72C",10); c.rect(635,524,688,550,"#FFC72C",10); c.rect(642,530,660,547,"#BFE9FF",3); c.rect(664,530,682,547,"#BFE9FF",3)
    c.ell(642,576,11,11,"#0A0A14"); c.ell(678,576,11,11,"#0A0A14")
    return c.out(), [(target[0]+6,target[1]+8,36),(250,80,38),(ax,520-tall[2]-47,36),(750,130,32),(340,552,58)]

def scene_space(b):
    c = Cv(); rnd = random.Random(42)
    c.grad("#050A1A","#1A0A3A")
    for _ in range(120):
        x,y = rnd.randint(10,890),rnd.randint(10,290)
        c.ell(x,y,rnd.choice([1,1.5,2]),rnd.choice([1,1.5,2]),rnd.choice(["#FFFFFF","#CFD8FF","#FFE9C7"]))
    if not b:                                              # DIFF 1 star cluster
        for _ in range(18):
            x=rnd.randint(680,758); y=rnd.randint(62,120)
            c.ell(x,y,rnd.choice([2,3,4]),rnd.choice([2,3,4]),"#FFFFF0")
    pc3 = "#FF8A3D" if not b else "#9B5DE5"               # DIFF 2 planet color
    c.ell(680,350,110,110,pc3)
    for i in range(4): c.ell(680,350,106-i*20,106-i*20,None,"#00000055",3)
    c.ell(680,340,165,55,"#CCA870"); c.ell(680,340,110,110,pc3); c.ell(680,340,148,48,None,"#CCA870",8)
    c.ell(200,200,70,70,"#E8E0CC"); c.ell(187,188,70,70,"#D8D0BC")
    c.ell(170,167,15,15,"#D0C8B0"); c.ell(220,212,10,10,"#D0C8B0")
    if not b: c.ell(195,237,12,12,"#C8C0A8")              # DIFF 3 crater
    fc4 = "#FF4757" if not b else "#2E86DE"               # DIFF 4 fin color
    c.rect(448,382,472,502,"#E8E8E8",6)
    c.poly([(448,382),(460,322),(472,382)],"#E03030")
    c.ell(460,452,14,14,"#9AD8F5")
    c.poly([(430,492),(448,480),(448,512)],fc4)
    c.poly([(472,480),(490,492),(472,512)],fc4)
    c.ell(460,508,18,10,"#FF8A3D"); c.ell(460,514,12,7,"#FFD93D")
    sx5,sy5 = 300,462
    c.rect(sx5-12,sy5-18,sx5+12,sy5+18,"#888888",4); c.ell(sx5,sy5-8,6,6,"#9AD8F5")
    if not b:                                             # DIFF 5 panel direction
        c.rect(sx5+12,sy5-8,sx5+70,sy5+8,"#2E86DE",4)
        c.rect(sx5-70,sy5-8,sx5-12,sy5+8,"#2E86DE",4)
    else:
        c.rect(sx5-8,sy5-54,sx5+8,sy5-18,"#2E86DE",4)
        c.rect(sx5-8,sy5+18,sx5+8,sy5+54,"#2E86DE",4)
    return c.out(), [(720,92,62),(680,350,120),(195,237,32),(460,492,52),(300,462,74)]

def scene_mountain(b):
    c = Cv(); rnd = random.Random(13)
    c.grad("#87CEEB","#D0EEFF",0,205)
    c.grad("#D0EEFF","#A8D8A8",205,405); c.rect(0,405,900,600,"#4A7A2A")
    c.poly([(0,405),(200,105),(380,355),(0,355)],"#CCCCCC")
    c.poly([(200,105),(340,305),(60,305)],"#FFFFFF")
    c.poly([(320,355),(520,65),(720,325),(280,325)],"#BBBBBB")
    c.poly([(520,65),(660,275),(380,275)],"#FFFFFF")
    if b: c.poly([(520,65),(620,225),(420,225)],"#FFFFFF")  # DIFF 5 more snow
    c.poly([(600,325),(800,135),(900,285),(900,325)],"#C8C8C8")
    c.poly([(800,135),(900,245),(700,245)],"#EEEEEE")
    rnd2 = random.Random(13)
    for tx in range(30,900,52):
        th=rnd2.randint(80,160); ty=rnd2.randint(362,422); pine(c,tx,ty,th)
    c.rect(380,412,520,512,"#8B6914"); c.poly([(360,412),(450,352),(540,412)],"#6B4A14")
    c.rect(395,447,435,512,"#5A3A0A")
    wx1,wy1=455,447; c.rect(wx1,wy1,wx1+40,wy1+36,"#FFFFFF",4); c.rect(wx1+4,wy1+4,wx1+36,wy1+32,"#9AD8F5")
    win_col = "#FFD66B" if not b else "#1C2350"           # DIFF 2 window lit
    c.rect(wx1+6,wy1+6,wx1+34,wy1+30,win_col)
    rc3 = "#4A90D9" if not b else "#2ECC71"               # DIFF 3 river color
    c.line([(105,502),(142,532),(180,562),(162,600)],rc3,20)
    c.line([(162,502),(202,542),(222,582),(204,600)],rc3,20)
    if not b: cloud(c,598,92,1.0)                         # DIFF 1 cloud
    cloud(c,152,112,0.9)
    if not b:                                             # DIFF 4 eagle
        ex4,ey4=750,172
        c.line([(ex4-30,ey4),(ex4,ey4-18),(ex4+30,ey4)],"#8B4513",7)
        c.ell(ex4+28,ey4-6,10,8,"#8B4513"); c.ell(ex4+34,ey4-6,5,4,"#FFD93D"); c.ell(ex4+38,ey4-7,3,2,"#333333")
    return c.out(), [(598,92,70),(475,460,46),(152,540,52),(750,172,56),(520,152,82)]

def scene_desert(b):
    c = Cv()
    c.grad("#FF8C42","#FFD93D",0,205); c.grad("#FFD93D","#F4E4C0",205,355); c.rect(0,355,900,600,"#E8D090")
    c.ell(200,482,280,158,"#DEC878"); c.ell(600,502,320,138,"#D4BE6E")
    c.ell(100,522,180,98,"#E8D090"); c.ell(800,512,200,88,"#E8D090")
    c.ell(820,100,54,54,"#FFF3A0"); c.ell(820,100,44,44,"#FFD93D")
    n_rays2 = 8 if not b else 6                           # DIFF 2 ray count
    for i in range(n_rays2):
        a=i*2*math.pi/n_rays2
        c.line([(820+int(math.cos(a)*48),100+int(math.sin(a)*48)),(820+int(math.cos(a)*64),100+int(math.sin(a)*64))],"#FFD93D",5)
    def cactus(cx2,cy2,h2,dr2):
        c.rect(cx2-16,cy2-h2,cx2+16,cy2,"#3D7A30",10)
        c.ell(cx2,cy2-int(h2*0.7),16,12,"#3D7A30")
        ax0=cx2-16; ax1=cx2-16+dr2*58
        c.rect(min(ax0,ax1),cy2-int(h2*0.88),max(ax0,ax1),cy2-int(h2*0.60),"#3D7A30",10)
        bx0=cx2-16+dr2*52; bx1=cx2-16+dr2*68
        c.rect(min(bx0,bx1),cy2-int(h2*0.88),max(bx0,bx1),cy2-int(h2*0.63),"#3D7A30",10)
    cactus(180,482,170,1 if not b else -1)                # DIFF 1 arm direction
    cactus(648,472,155,-1)
    if not b:                                             # DIFF 3 missing camel
        cmx,cmy=450,422
        c.ell(cmx,cmy,55,30,"#C8A464"); c.ell(cmx+32,cmy-16,22,18,"#C8A464")
        c.ell(cmx+10,cmy-40,14,22,"#C8A464")
        for lx in (-30,-10,30,50): c.rect(cmx+lx,cmy+22,cmx+lx+12,cmy+65,"#B89050")
        c.ell(cmx+50,cmy-20,5,4,"#0A0A0A")
    or4 = 70 if not b else 44                             # DIFF 4 oasis size
    c.ell(760,502,or4,int(or4*0.5),"#1E8BC3"); c.ell(760,502,or4-10,int(or4*0.4),"#2EAAD8")
    palm(c,760,int(502-or4*0.4))
    rc5 = "#8B7355" if not b else "#888888"               # DIFF 5 rock color
    c.ell(90,492,50,32,rc5); c.ell(100,482,36,22,rc5)
    return c.out(), [(180,392,92),(820,100,70),(450,432,72),(760,502,82),(95,488,56)]

def scene_harbor(b):
    c = Cv()
    c.grad("#87CEEB","#C5E8FA",0,305); c.grad("#1E8BC3","#0A5F9A",305,600)
    for wy in range(322,600,25): c.ell(450,wy,440,7,"#1E9CD7")
    c.rect(0,452,900,480,"#8B6914"); c.rect(0,452,900,462,"#A07840")
    for px in range(20,900,80): c.rect(px,462,px+16,542,"#7A5A28")
    c.rect(820,292,860,452,"#F5F5F5")
    for iy in range(295,445,30): c.rect(820,iy,860,iy+15,"#E03030")
    c.rect(825,287,855,297,"#888888"); c.rect(820,442,860,470,"#888888")
    lc5 = "#FFE9A8" if not b else "#555555"               # DIFF 1 lighthouse light
    c.ell(840,284,24,24,lc5); c.ell(840,284,16,16,"#FFD93D" if not b else "#888888")
    sc5 = "#FF4757" if not b else "#2E86DE"               # DIFF 2 sail color
    c.poly([(100,442),(220,442),(200,462),(120,462)],"#F5F0E8")
    c.line([(160,322),(160,442)],"#8B6914",6)
    c.poly([(162,327),(162,442),(230,422)],sc5)
    c.poly([(158,327),(158,402),(90,392)],"#FFFFFF")
    c.poly([(350,442),(490,442),(470,462),(370,462)],"#F5F0E8")
    c.line([(420,312),(420,442)],"#8B6914",6)
    c.poly([(422,317),(422,442),(500,417)],"#FFD93D")
    c.poly([(418,317),(418,392),(340,377)],"#FFFFFF")
    if not b:                                             # DIFF 3 missing buoy
        c.ell(640,412,18,24,"#FF4757"); c.rect(638,390,642,410,"#F5F5F5"); c.ell(640,390,6,6,"#FF4757")
    c.rect(258,362,278,452,"#FFD93D")
    if not b:                                             # DIFF 4 crane angle
        c.line([(268,362),(340,292),(410,312)],"#FFD93D",10)
        c.line([(340,292),(340,362)],"#FFD93D",6)
    else:
        c.line([(268,362),(268,282),(340,302)],"#FFD93D",10)
        c.line([(268,282),(340,302)],"#FFD93D",6)
    if not b:                                             # DIFF 5 missing seagull
        c.line([(550-20,182),(550,172),(550+20,182)],"#FFFFFF",5)
        c.ell(568,176,8,7,"#FFD93D"); c.ell(574,175,4,3,"#333333")
    c.line([(680,202),(700,192),(720,202)],"#FFFFFF",5)
    return c.out(), [(840,284,44),(162,377,92),(640,410,38),(335,322,62),(550,178,52)]

# ============================================================ LEVELS (15 total)
TIERS = [("BEGINNER","#2ED573","5 LEVELS · 3 DIFFS"),
         ("INTERMEDIATE","#FFA502","5 LEVELS · 4 DIFFS"),
         ("EXPERT","#FF4757","5 LEVELS · 5 DIFFS")]

LEVELS = [
    dict(name="BEGINNER",  color="#2ED573", fn=scene_country,    tier=0, tip="TIP: look for missing objects and color changes"),
    dict(name="BEGINNER",  color="#2ED573", fn=scene_beach,      tier=0, tip="TIP: check the sky, props, and colors carefully"),
    dict(name="BEGINNER",  color="#2ED573", fn=scene_playground, tier=0, tip="TIP: compare equipment and tree colors"),
    dict(name="BEGINNER",  color="#2ED573", fn=scene_farm,       tier=0, tip="TIP: look at the sun, clouds, and hay bales"),
    dict(name="BEGINNER",  color="#2ED573", fn=scene_kitchen,    tier=0, tip="TIP: spot missing items and color changes"),
    dict(name="INTERMEDIATE", color="#FFA502", fn=scene_sea,     tier=1, tip="TIP: compare fish colors, directions and groups"),
    dict(name="INTERMEDIATE", color="#FFA502", fn=scene_forest,  tier=1, tip="TIP: look at mushrooms, wildlife, and the river"),
    dict(name="INTERMEDIATE", color="#FFA502", fn=scene_park,    tier=1, tip="TIP: check bench, fountain height, lamp, ducks"),
    dict(name="INTERMEDIATE", color="#FFA502", fn=scene_market,  tier=1, tip="TIP: compare signs, colors, and decorations"),
    dict(name="INTERMEDIATE", color="#FFA502", fn=scene_library, tier=1, tip="TIP: check books, lamp, plant, and the cat"),
    dict(name="EXPERT",    color="#FF4757", fn=scene_city,       tier=2, tip="TIP: scan windows, stars, antenna, and cars"),
    dict(name="EXPERT",    color="#FF4757", fn=scene_space,      tier=2, tip="TIP: compare stars, planet, rocket, satellite"),
    dict(name="EXPERT",    color="#FF4757", fn=scene_mountain,   tier=2, tip="TIP: snow, window, river, clouds, eagle"),
    dict(name="EXPERT",    color="#FF4757", fn=scene_desert,     tier=2, tip="TIP: cactus, sun rays, camel, oasis, rocks"),
    dict(name="EXPERT",    color="#FF4757", fn=scene_harbor,     tier=2, tip="TIP: lighthouse, sails, buoy, crane, seagull"),
]
for L in LEVELS:
    L["A"],L["diffs"] = L["fn"](False); L["B"],_ = L["fn"](True); L["n"] = len(L["diffs"])

def make_panel(img):
    m = Image.new("L",(PW*3,PH*3),0); ImageDraw.Draw(m).rounded_rectangle((0,0,PW*3-1,PH*3-1),radius=90,fill=255)
    m = m.resize((PW,PH),Image.LANCZOS)
    out = Image.new("RGBA",(PW,PH)); out.paste(img,(0,0)); out.putalpha(m)
    bd = Image.new("RGBA",(PW*3,PH*3),(0,0,0,0)); ImageDraw.Draw(bd).rounded_rectangle((0,0,PW*3-1,PH*3-1),radius=90,outline=(255,255,255,235),width=15)
    return Image.alpha_composite(out,bd.resize((PW,PH),Image.LANCZOS))
for L in LEVELS: L["PA"],L["PB"] = make_panel(L["A"]),make_panel(L["B"])
SH = Image.new("RGBA",(PW+120,PH+120),(0,0,0,0)); ImageDraw.Draw(SH).rounded_rectangle((60,60,60+PW,60+PH),radius=30,fill=(0,0,0,175))
SH = SH.filter(ImageFilter.GaussianBlur(18))
yy,xx = np.mgrid[0:H,0:W]; tt_ = (xx/W*0.55+yy/H*0.45)[...,None]
BG = Image.fromarray((np.array(RGB("#0B1330"))*(1-tt_)+np.array(RGB("#25397F"))*tt_).astype("uint8"))
vig = np.clip(1-0.38*(((xx-W/2)/(W/2))**2+((yy-H/2)/(H/2))**2)/2,0,1)[...,None]
BG = Image.fromarray((np.array(BG)*vig).astype("uint8"))
BLACK = Image.new("RGB",(W,H),(0,0,0))
_r = random.Random(11)
BOKEH = [(_r.uniform(0,W),_r.uniform(0,H),_r.uniform(25,80),_r.uniform(12,30),_r.uniform(8,22),_r.uniform(0,6)) for _ in range(11)]
LX,RX,PY = 40,980,160

@lru_cache(None)
def ring_patch(r,a):
    S=3; sz=2*r+40; im=Image.new("RGBA",(sz*S,sz*S),(0,0,0,0)); dd=ImageDraw.Draw(im); cv=sz*S//2
    def e(rad,**k): dd.ellipse((cv-rad*S,cv-rad*S,cv+rad*S,cv+rad*S),**k)
    e(r+6,fill=(255,45,149,int(a*0.04))); e(r+7,outline=(255,255,255,a),width=15*S); e(r+4,outline=(255,45,149,a),width=9*S)
    return im.resize((sz,sz),Image.LANCZOS)
@lru_cache(None)
def timer_patch(q,col):
    S=4; sz=270; im=Image.new("RGBA",(sz*S,sz*S),(0,0,0,0)); dd=ImageDraw.Draw(im); cv=sz*S//2; R=112*S
    dd.ellipse((cv-R,cv-R,cv+R,cv+R),fill=(10,18,52,235)); dd.ellipse((cv-R,cv-R,cv+R,cv+R),outline=(40,58,120,255),width=18*S)
    if q>0: dd.arc((cv-R,cv-R,cv+R,cv+R),-90,-90+360*q/1000,fill=RGB(col),width=18*S)
    return im.resize((sz,sz),Image.LANCZOS)

segs=[]; _t=0.0
def add(k,dur,lv=None):
    global _t; segs.append((k,_t,dur,lv)); _t+=dur
add("intro",5)
for i,L in enumerate(LEVELS):
    add("card",3,i); add("play",30,i); add("reveal",1.4+1.5*L["n"]+1.6,i)
add("outro",12)
TOTAL=_t
def seg_at(t):
    for s in segs:
        if s[1]<=t<s[1]+s[2]: return s
    return segs[-1]
def ease(x): x=max(0,min(1,x)); return 1-(1-x)**3
def ap(lt,t0,d=0.5): return ease((lt-t0)/d)

def a_(col,a): r=RGB(col); return (r[0],r[1],r[2],int(255*max(0,min(1,a))))
def pill(d,box,col,text,kind="heavy",size=34,tcol="#0B1330",alpha=1,outline=None):
    d.rounded_rectangle(box,radius=(box[3]-box[1])//2,fill=a_(col,alpha) if col else None,outline=outline,width=3)
    f=fit(d,text,kind,size,box[2]-box[0]-40); d.text(((box[0]+box[2])/2,(box[1]+box[3])/2+1),text,font=f,fill=a_(tcol,alpha),anchor="mm")
def text_a(d,xy,s,kind,size,col,a=1,dy=0,anchor="mm"):
    if a<=0: return
    d.text((xy[0],xy[1]+dy*(1-a)),s,font=F(kind,size),fill=a_(col,a),anchor=anchor)

def draw_particles(d,cx,cy,age,lv_i,diff_i):
    if age<=0 or age>1.1: return
    prng=random.Random(diff_i*11+lv_i*37)
    cols=["#FF2D95","#FFD23F","#2ED573","#38BDF8","#FF8A3D","#FFFFFF","#C77DFF"]
    for _ in range(22):
        ang=prng.uniform(0,2*math.pi); spd=prng.uniform(60,180)
        sz=prng.uniform(3,9); pc=prng.choice(cols)
        ppx=cx+spd*age*math.cos(ang); ppy=cy+spd*age*math.sin(ang)+70*age*age
        pa=max(0.0,1.0-age/1.0); ps=sz*pa
        if ps<0.5: continue
        d.ellipse((ppx-ps,ppy-ps,ppx+ps,ppy+ps),fill=a_(pc,pa))

def draw_game(fr,d,lv,lt,phase):
    L=LEVELS[lv]; col=L["color"]
    pill(d,(40,40,470,112),col,f"LEVEL {lv+1}  ·  {L['name']}",size=36)
    d.text((960,76),"SPOT THE DIFFERENCE",font=F("heavy",50),fill=(255,255,255,255),anchor="mm")
    pill(d,(1510,40,1880,112),"#FFFFFF",f"{L['n']} DIFFS","bold",36,"#FFFFFF",0.0,outline=(255,255,255,200))
    d.text((1695,77),f"{L['n']} DIFFS",font=F("bold",36),fill=(255,255,255,255),anchor="mm")
    for x in (LX,RX): fr.paste(SH,(x-60,PY-60+12),SH)
    fr.paste(L["PA"],(LX,PY),L["PA"]); fr.paste(L["PB"],(RX,PY),L["PB"])
    found=0
    if phase=="play":
        rem=30-lt; q=rem/30; num=math.ceil(rem); e=num-rem
        tcol="#38BDF8" if rem>10 else ("#FFA502" if rem>5 else "#FF4757")
        fillw=1800*q; barc=tcol
    else:
        rev=lt; tcol="#2ED573"; barc="#2ED573"
        found=sum(1 for i in range(L["n"]) if rev>=1.4+1.5*i)
        fillw=1800*found/L["n"]
    d.rounded_rectangle((60,792,1860,808),radius=8,fill=(36,54,110,255))
    if fillw>4: d.rounded_rectangle((60,792,60+int(fillw),808),radius=8,fill=a_(barc,1))
    if phase=="play":
        fr.paste(timer_patch(int(q*1000),tcol),(960-135,935-135),timer_patch(int(q*1000),tcol))
        if lt<0.9: d.text((960,937),"GO!",font=F("heavy",80),fill=a_("#FFFFFF",1),anchor="mm")
        else:
            sz=100+(22*max(0,1-e*4) if rem<=10 else 0)
            d.text((960,937),str(num),font=F("heavy",int(sz)),fill=a_("#FF6B7A" if rem<=5 else "#FFFFFF",1),anchor="mm")
        tx=fit(d,L["tip"],"reg",30,700)
        d.text((1420,935),L["tip"],font=tx,fill=(190,206,250,255),anchor="mm")
    else:
        g_q=1000 if found==L["n"] else int(1000*found/L["n"])
        fr.paste(timer_patch(g_q,"#2ED573"),(960-135,935-135),timer_patch(g_q,"#2ED573"))
        if lt<1.4: d.text((960,937),"0",font=F("heavy",100),fill=a_("#FF6B7A",1),anchor="mm")
        elif lt<1.4+L["n"]*1.5:
            d.text((960,925),f"{found}/{L['n']}",font=F("heavy",80),fill=a_("#FFFFFF",1),anchor="mm")
            d.text((960,982),"FOUND",font=F("bold",24),fill=(46,213,115,255),anchor="mm")
    n=L["n"]; x0=480-(n-1)*30
    in_cel=phase=="reveal" and lt>=1.4+L["n"]*1.5
    if not in_cel:
        d.text((480,880),"DIFFERENCES",font=F("bold",22),fill=(170,190,240,255),anchor="mm")
        for i in range(n):
            on=i<found
            d.ellipse((x0+i*60-20,935-20,x0+i*60+20,935+20),fill=a_("#2ED573",1) if on else None,outline=(120,140,210,255) if not on else None,width=4)
            if on: d.text((x0+i*60,936),str(i+1),font=F("heavy",24),fill=a_("#0B1330",1),anchor="mm")
            else: d.text((x0+i*60,936),"?",font=F("heavy",24),fill=(120,140,210,255),anchor="mm")
    if phase=="reveal":
        for i,(cx,cy,r) in enumerate(L["diffs"]):
            a=lt-(1.4+1.5*i)
            if a<0: continue
            p=min(1,a/0.35); e_=ease(p)
            rr=int(r*(1+(1-e_)*0.9)*(1+(0.04*math.sin(a*6) if p>=1 else 0)))
            al=int(e_*255)//17*17
            patch=ring_patch(rr,al)
            for px in (LX,RX):
                fr.paste(patch,(px+cx-patch.width//2,PY+cy-patch.height//2),patch)
                bx=min(PW-26,cx+int(r*0.72)); by=max(26,cy-int(r*0.72))
                if p>=0.6:
                    s_=min(1,(p-0.6)/0.4)
                    d.ellipse((px+bx-22*s_,PY+by-22*s_,px+bx+22*s_,PY+by+22*s_),fill=(255,45,149,255),outline=(255,255,255,255),width=3)
                    if s_>.8: d.text((px+bx,PY+by+1),str(i+1),font=F("heavy",26),fill=(255,255,255,255),anchor="mm")
                draw_particles(d,px+cx,PY+cy,a,lv,i)
        if lt<1.4:
            vfade=max(0.0,math.sin(math.pi*min(lt,0.5)/0.5))*0.72
            if vfade>0.02:
                for ri in range(5):
                    th=28+ri*20; alp=int(vfade*190*max(0,1-ri*0.17))
                    if alp<4: break
                    d.rectangle((0,0,W,th),fill=(210,30,50,alp)); d.rectangle((0,H-th,W,H),fill=(210,30,50,alp))
                    d.rectangle((0,0,th,H),fill=(210,30,50,alp)); d.rectangle((W-th,0,W,H),fill=(210,30,50,alp))
            bp=ease(min(1.0,lt/0.35)) if lt<0.7 else ease(max(0.0,1.0-(lt-0.7)/0.4))
            bh=int(72*bp)
            if bh>0: d.rectangle((0,0,W,bh),fill=(0,0,0,240)); d.rectangle((0,H-bh,W,H),fill=(0,0,0,240))
            if lt>0.3:
                ta=min(1.0,(lt-0.3)/0.45); tb=max(0.0,1.0-(lt-0.95)/0.35) if lt>0.95 else 1.0
                alpha_t=ta*tb; slide=int(28*(1-ease(min(1.0,(lt-0.3)/0.45))))
                d.text((960,486+slide),"REVEALING",font=F("heavy",102),fill=(255,255,255,int(255*alpha_t)),anchor="mm")
                d.text((960,598+slide),"ANSWERS",font=F("heavy",102),fill=a_(col,int(255*alpha_t)),anchor="mm")
                if lt>0.55 and alpha_t>0.1:
                    nd=int((lt-0.55)*6)%4+1
                    d.text((960,695),"· "*nd,font=F("reg",60),fill=(200,220,255,int(140*alpha_t)),anchor="mm")
        te=1.4+L["n"]*1.5
        if lt>=te:
            ct=lt-te; ca=min(1.0,ct/0.4); cb=max(0.0,1.0-(ct-1.0)/0.6) if ct>1.0 else 1.0; alpha_c=ca*cb
            if alpha_c>0.01:
                crng=random.Random(77+lv)
                for _ in range(30):
                    pcol=crng.choice(["#FFD23F","#FF2D95","#2ED573","#38BDF8","#FF8A3D","#FFFFFF"])
                    ang=crng.uniform(0,2*math.pi); spd=crng.uniform(220,520)
                    cpx=960+spd*ct*math.cos(ang); cpy=540+spd*ct*math.sin(ang)+160*ct*ct
                    ps=crng.uniform(5,13)*max(0,1-ct/1.5)
                    if ps>0.5 and 10<cpx<W-10 and 10<cpy<H-10:
                        d.ellipse((cpx-ps,cpy-ps,cpx+ps,cpy+ps),fill=a_(pcol,alpha_c*0.9))
                cel_sz=int(78-14*ease(min(1.0,ct/0.4)))
                fcel=fit(d,"ALL DIFFERENCES FOUND!","heavy",cel_sz,W-240)
                d.text((960,937),"ALL DIFFERENCES FOUND!",font=fcel,fill=a_("#2ED573",alpha_c),anchor="mm")
                for di in range(5):
                    dcx=960+(di-2)*36
                    d.ellipse((dcx-10,1002,dcx+10,1022),fill=a_("#FFD23F",alpha_c*0.9))

def draw_card(fr,d,lv,lt):
    L=LEVELS[lv]; col=L["color"]
    a=ap(lt,0.05,0.5); b=ap(lt,0.35,0.5); cv=ap(lt,0.7,0.5)
    text_a(d,(960,330),f"LEVEL {lv+1}","heavy",190,"#FFFFFF",a,40)
    text_a(d,(960,520),L["name"],"heavy",130,col,b,40)
    tier=L["tier"]
    for i in range(3):
        on=i<=tier; cx2=960+(i-1)*90
        d.ellipse((cx2-28,650-28,cx2+28,650+28),fill=a_(col,cv) if on else None,outline=(120,140,210,int(255*cv)),width=5)
    text_a(d,(960,780),f"Find {L['n']} differences in 30 seconds","bold",52,"#DCE6FF",cv,20)

def draw_intro(fr,d,lt):
    a=ap(lt,0.1,0.7); cx2,cy2 = 960, 285+(1-a)*-40; ca=int(255*a)
    d.ellipse((cx2-72,cy2-72,cx2+72,cy2+72),outline=(255,255,255,ca),width=16)
    d.line([(cx2+52,cy2+52),(cx2+112,cy2+112)],fill=(255,71,149,ca),width=26)
    d.ellipse((cx2+101,cy2+101,cx2+123,cy2+123),fill=(255,71,149,ca))
    d.line([(cx2-28,cy2-14),(cx2+28,cy2-14)],fill=(255,255,255,ca),width=10)
    d.line([(cx2-28,cy2+16),(cx2+28,cy2+16)],fill=(255,255,255,ca),width=10)
    d.line([(cx2+22,cy2-34),(cx2-22,cy2+36)],fill=(255,71,149,ca),width=9)
    text_a(d,(960,530),"SPOT THE","heavy",150,"#FFFFFF",ap(lt,0.5),40)
    text_a(d,(960,680),"DIFFERENCE","heavy",150,"#FFD23F",ap(lt,0.8),40)
    text_a(d,(960,800),"15 Levels  ·  Can you find them all?","reg",52,"#C9D6FF",ap(lt,1.5),20)
    for i,(tn,tc,td) in enumerate(TIERS):
        ca_=ap(lt,2.2+i*0.45,0.5); x=960+(i-1)*420
        if ca_>0: pill(d,(x-205,880,x+205,960),tc,f"{tn}  ·  {td}",size=28,alpha=ca_)

def draw_outro(fr,d,lt):
    text_a(d,(960,340),"HOW MANY DID","heavy",130,"#FFFFFF",ap(lt,0.2),40)
    text_a(d,(960,480),"YOU FIND?","heavy",150,"#FFD23F",ap(lt,0.5),40)
    total_diffs=sum(L["n"] for L in LEVELS)
    text_a(d,(960,620),f"Score out of {total_diffs} · Comment below!","bold",54,"#DCE6FF",ap(lt,1.3),20)
    text_a(d,(960,730),"Like  ·  Share  ·  Subscribe for more puzzles","reg",44,"#9FB4F0",ap(lt,2.0),20)
    text_a(d,(960,830),"New puzzle video every week!","reg",38,"#7A9AE0",ap(lt,3.5),20)
    for i,tc in enumerate(("#2ED573","#FFA502","#FF4757")):
        a=ap(lt,2.6+i*0.3,0.4)
        if a>0: d.ellipse((960+(i-1)*140-32,920-32,960+(i-1)*140+32,920+32),fill=a_(tc,a))

def render(t):
    kind,s,dur,lv=seg_at(t); lt=t-s
    fr=BG.copy(); d=ImageDraw.Draw(fr,"RGBA")
    for x,y,r,al,v,ph in BOKEH:
        xx_=(x+v*t*3)%(W+200)-100; yy_=y+math.sin(t*0.4+ph)*30
        d.ellipse((xx_-r,yy_-r,xx_+r,yy_+r),fill=(140,180,255,int(al)))
    if kind=="intro": draw_intro(fr,d,lt)
    elif kind=="card": draw_card(fr,d,lv,lt)
    elif kind=="outro": draw_outro(fr,d,lt)
    else: draw_game(fr,d,lv,lt,kind)
    f=1.0
    if kind in ("intro","card","play","outro"): f=min(f,lt/0.4)
    if kind in ("intro","card","reveal","outro"): f=min(f,(dur-lt)/0.4)
    f=max(0,min(1,f))
    if f<1: fr=Image.blend(BLACK,fr,f)
    return fr

# ============================================================ AUDIO
N=int((TOTAL+1.0)*SR)
rng=np.random.default_rng(5)
def mf(m): return 440*2**((m-69)/12)
def put(buf,sig,t0,g=1.0):
    i=int(t0*SR)
    if i>=len(buf): return
    j=min(len(buf),i+len(sig)); buf[i:j]+=sig[:j-i]*g
def tarr(d): return np.arange(int(d*SR))/SR
def tick(f,g=1.0):
    t=tarr(0.12); n=rng.standard_normal(len(t))
    return g*(np.sin(2*np.pi*f*t)*np.exp(-t*70)+0.5*np.sin(2*np.pi*f*0.5*t)*np.exp(-t*50)+0.35*n*np.exp(-t*220))
def beep(f,d=0.16):
    t=tarr(d); env=np.minimum(1,t/0.005)*np.exp(-t*7)
    return (np.sin(2*np.pi*f*t)+0.3*np.sin(4*np.pi*f*t))*env
def bell(f,d=1.4):
    t=tarr(d); s=0
    for k,a,dc in ((1,1,3.0),(2.76,0.45,5),(5.4,0.2,8),(0.5,0.35,2.5)): s=s+a*np.sin(2*np.pi*f*k*t)*np.exp(-t*dc)
    return s*np.minimum(1,t/0.003)
def buzzer(d=0.9):
    t=tarr(d); s=0
    for f0 in (196,207.7):
        for k in range(1,9): s=s+np.sin(2*np.pi*f0*k*t)/k
    return s*np.minimum(1,t/0.01)*np.minimum(1,(d-t)/0.15)*0.5
def whoosh(d=0.8,f0=250,f1=2200):
    t=tarr(d); env=np.sin(np.pi*t/d)**2
    ph=2*np.pi*np.cumsum(np.linspace(f0,f1,len(t)))/SR
    n=rng.standard_normal(len(t)); n=np.convolve(n,np.ones(10)/10,"same")
    return (np.sin(ph)*0.25+n*0.9)*env
def impact(d=1.8):
    t=tarr(d); return np.sin(2*np.pi*(48+60*np.exp(-t*8))*t)*np.exp(-t*2.5)+0.4*rng.standard_normal(len(t))*np.exp(-t*30)
def pop(): t=tarr(0.25); return np.sin(2*np.pi*(500+900*t*4)*t)*np.exp(-t*20)

def build_audio():
    fx=np.zeros(N); mu=np.zeros(N)
    beat=60/96; bar=4*beat
    prog=[(36,[60,64,67]),(31,[59,62,67]),(33,[60,64,69]),(29,[60,65,69])]
    for bi in range(int(TOTAL/bar)+2):
        t0=bi*bar; bass,pad=prog[bi%4]
        tt=tarr(bar+0.7); env=np.minimum(1,tt/0.4)*np.minimum(1,(bar+0.7-tt)/0.7)
        for p in pad:
            f=mf(p); put(mu,(np.sin(2*np.pi*f*tt)+0.3*np.sin(4*np.pi*f*tt)+np.sin(2*np.pi*f*1.004*tt))*env*0.035,t0)
        for bt in (0,2,2.5):
            tb=tarr(0.9); put(mu,(np.sin(2*np.pi*mf(bass)*tb)+0.25*np.sin(4*np.pi*mf(bass)*tb))*np.exp(-tb*3.5)*np.minimum(1,tb/0.005)*0.2,t0+bt*beat)
        notes=pad+[pad[0]+12]; pat=[0,1,2,3,2,1,3,2]
        for k in range(8):
            f=mf(notes[pat[k]]+12); ta=tarr(0.6)
            put(mu,(np.sin(2*np.pi*f*ta)+0.3*np.sin(4*np.pi*f*ta)+0.1*np.sin(6*np.pi*f*ta))*np.exp(-ta*8)*np.minimum(1,ta/0.004)*0.07,t0+k*beat/2)
    pts=[(0,1.0)]
    for kind,s,dur,lv in segs:
        if kind=="play": pts+=[(s-0.1,0.9),(s+0.6,0.38),(s+dur-0.2,0.38),(s+dur+0.5,0.9)]
    pts+=[(TOTAL+1,0.9)]
    gain=np.interp(np.arange(N)/SR,[p[0] for p in pts],[p[1] for p in pts])
    mu*=gain; mu*=np.clip((TOTAL+0.6-np.arange(N)/SR)/1.5,0,1)
    for kind,s,dur,lv in segs:
        if kind=="intro":
            put(fx,impact(),s+0.5,0.9); put(fx,whoosh(0.7,200,1500),s+0.0,0.5)
            for i in range(3): put(fx,bell(mf(72+i*4),1.0),s+2.2+i*0.45,0.25)
        if kind=="card":
            put(fx,whoosh(0.8),s,0.55)
            tier=LEVELS[lv]["tier"]
            for i in range(tier+1): put(fx,bell(mf(76+i*3),0.8),s+0.8+i*0.15,0.25)
        if kind=="play":
            put(fx,bell(mf(79),1.0),s,0.5); put(fx,bell(mf(84),1.2),s+0.12,0.5)
            for k in range(30):
                rem=30-k; tm=s+k
                if rem>5:
                    put(fx,tick(2000 if k%2==0 else 1300,0.85 if rem>10 else 1.0),tm,0.8)
                    if 5<rem<=10: put(fx,tick(1600,0.6),tm+0.5,0.7)
                else:
                    put(fx,beep(1175 if rem>1 else 1568,0.18),tm,0.55)
                    put(fx,tick(2200,0.5),tm+0.5,0.6)
            put(fx,buzzer(0.5),s+30,0.22)
        if kind=="reveal":
            n=LEVELS[lv]["n"]
            put(fx,impact(1.5),s,0.78); put(fx,whoosh(0.65,300,2800),s,0.42)
            for i in range(n):
                tm=s+1.4+i*1.5
                put(fx,pop(),tm,0.6); put(fx,bell(mf(79+i*2+(i//2)),1.5),tm+0.1,0.55)
            te=s+1.4+n*1.5
            for j,m in enumerate((72,76,79,84,88,91)): put(fx,bell(mf(m+12),1.6),te+j*0.07,0.45)
            put(fx,impact(0.8),te,0.38)
        if kind=="outro":
            put(fx,whoosh(0.8,300,2500),s,0.4)
            for j,m in enumerate((72,76,79,84,88,91,96)): put(fx,bell(mf(m),1.8),s+0.3+j*0.14,0.38)
    mix=mu*1.0+fx*0.55
    mix=np.tanh(mix*1.2); mix=mix/np.max(np.abs(mix))*0.89
    stereo=np.stack([mix,np.roll(mix,12)*0.98],1)
    pcm=(stereo*32767).astype("<i2")
    _fname = globals().get("_AUDIO_FILENAME", "audio_long.wav")
    path=f"{OUT}/{_fname}"
    with wave.open(path,"wb") as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
    return path

if __name__=="__main__":
    if len(sys.argv)>1 and sys.argv[1]=="stills":
        os.makedirs(f"{OUT}/stills_long",exist_ok=True)
        times=[3.5]
        for lv in range(len(LEVELS)):
            s0=[x for x in segs if x[3]==lv]
            times+=[s0[0][1]+1.5, s0[1][1]+14, s0[2][1]+s0[2][2]-1]
        times+=[TOTAL-5]
        for i,t in enumerate(times): render(t).save(f"{OUT}/stills_long/s{i:02d}_{t:.1f}.png")
        print("stills done",TOTAL); sys.exit()
    print(f"total {TOTAL:.1f}s = {TOTAL/60:.1f} min")
    wav=build_audio(); print("audio ok")
    out=f"{OUT}/spot_the_difference_ep01.mp4"
    p=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-",
                        "-i",wav,
                        "-vf","scale=3840:2160:flags=lanczos",
                        "-c:v","libx264","-preset","slow","-tune","animation",
                        "-b:v","20M","-maxrate","25M","-bufsize","50M",
                        "-pix_fmt","yuv420p","-c:a","aac","-b:a","320k",
                        "-t",f"{TOTAL}","-movflags","+faststart",out],stdin=subprocess.PIPE)
    nf=int(TOTAL*FPS)
    for i in range(nf):
        p.stdin.write(render(i/FPS).tobytes())
        if i%600==0: print(f"{i}/{nf} ({i/FPS:.0f}s / {TOTAL:.0f}s)",flush=True)
    p.stdin.close(); p.wait(); print("done",out)
