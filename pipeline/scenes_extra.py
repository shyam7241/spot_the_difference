"""
Extra scene functions for EagleEyePuzzles episodes.
Each scene: (b: bool) -> (PIL.Image, list[tuple(cx,cy,r)])
  b=False → original (A)   b=True → modified (B)
30 new scenes: 10 Beginner (3 diffs) · 10 Intermediate (4 diffs) · 10 Expert (5 diffs)
"""
import math, random
from PIL import Image
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from make_long import Cv, cloud, pine, palm   # re-use helpers

# ── BEGINNER (3 diffs each) ───────────────────────────────────────────────────

def scene_jungle(b):
    c = Cv()
    c.grad("#1A6B2A","#2D9A3E",0,210); c.grad("#2D9A3E","#1A5A1A",210,420); c.rect(0,420,900,600,"#2A4A1A")
    for tx,ty in ((60,320),(160,280),(700,300),(800,260),(840,340)): pine(c,tx,ty,180)
    # vines
    for vx in (280,320,580,620):
        for vy in range(0,320,40): c.ell(vx+random.Random(vx+vy).randint(-8,8),vy,7,7,"#1A7A1A")
        c.line([(vx,0),(vx+random.Random(vx).randint(-10,10),320)],"#1A7A1A",5)
    # waterfall
    wc = "#4A90D9" if not b else "#2ECC71"          # DIFF 1 waterfall color
    for wx in range(390,440,8): c.line([(wx,0),(wx+random.Random(wx).randint(-6,6),250)],wc,4)
    c.ell(415,260,38,18,"#7EC8E3")
    # monkey
    if not b:                                        # DIFF 2 monkey missing
        mx,my = 550,180
        c.ell(mx,my,24,20,"#8B6914"); c.ell(mx+16,my-14,15,13,"#8B6914")
        c.ell(mx+16,my-14,10,8,"#D2A060"); c.ell(mx+22,my-14,4,3,"#333333")
        c.ell(mx-20,my+8,5,14,"#8B6914"); c.ell(mx+20,my+8,5,14,"#8B6914")
    # parrot
    bc = "#FF4757" if not b else "#2E86DE"          # DIFF 3 bird color
    bx,by = 240,140
    c.ell(bx,by,20,16,bc); c.ell(bx+12,by-8,12,10,bc)
    c.poly([(bx+18,by-10),(bx+30,by-6),(bx+16,by-2)],bc)
    c.ell(bx+16,by-10,4,3,"#FFD93D"); c.ell(bx+18,by-11,2,2,"#333333")
    c.line([(bx-16,by+8),(bx-30,by+12)],"#8B4513",5)
    return c.out(), [(415,255,56),(550,180,50),(245,138,44)]

def scene_arctic(b):
    c = Cv()
    c.grad("#B0D8F0","#E8F4FC",0,240); c.grad("#E8F4FC","#FFFFFF",240,380); c.rect(0,380,900,600,"#F0F8FF")
    for mx,mh in ((200,180),(500,220),(750,160)): c.poly([(mx-mh,380),(mx,380-mh),(mx+mh,380)],"#DDEEFF")
    # igloo
    c.ell(450,420,110,80,"#FFFFFF"); c.ell(450,420,100,70,"#F0F8FF")
    dc = "#4A90D9" if not b else "#FF6B35"          # DIFF 1 igloo door color
    c.ell(450,470,34,40,dc); c.ell(450,470,26,32,"#2A5A80" if not b else "#C04A18")
    # aurora
    ac = "#2ED573" if not b else "#9B59B6"          # DIFF 2 aurora color
    for ax in range(0,900,80):
        ay = 80+int(math.sin(ax*0.02)*30)
        c.line([(ax,ay),(ax+60,ay+20),(ax+120,ay-10)],ac,8)
    # penguin
    if not b:                                        # DIFF 3 penguin missing
        px,py = 650,400
        c.ell(px,py,20,28,"#1A1A1A"); c.ell(px,py+4,12,18,"#FFFFFF")
        c.ell(px,py-20,15,15,"#1A1A1A"); c.ell(px,py-20,10,10,"#FFFFFF")
        c.ell(px,py-20,4,3,"#FFD93D"); c.ell(px,py-18,2,2,"#333333")
    cloud(c,180,80,0.8); cloud(c,680,100,0.9)
    return c.out(), [(450,460,55),(200,80,80),(650,400,48)]

def scene_zoo(b):
    c = Cv()
    c.rect(0,0,900,600,"#8BC34A"); c.rect(0,420,900,600,"#5D8A28"); c.rect(0,420,900,435,"#A07840")
    # entrance arch
    c.rect(380,80,520,420,"#F5E6C8"); c.poly([(360,80),(450,20),(540,80)],"#E8D080")
    # elephant
    ec = "#808080" if not b else "#A05020"          # DIFF 1 elephant color
    c.ell(200,370,70,50,ec); c.ell(240,330,45,40,ec)
    c.ell(254,330,16,14,"#FFD93D"); c.ell(258,330,5,4,"#333333")
    c.line([(218,370),(190,420),(210,420)],"#808080" if not b else "#A05020",14)
    c.line([(230,370),(210,420),(230,420)],"#808080" if not b else "#A05020",14)
    c.line([(232,375),(260,390),(260,420)],"#808080" if not b else "#A05020",12)
    c.line([(250,330),(240,375),(224,420),(244,420)],"#808080" if not b else "#A05020",12)
    # giraffe
    gc = "#F0A030" if not b else "#FF6060"          # DIFF 2 giraffe spots
    c.rect(620,220,660,420,"#F0C060"); c.ell(650,200,30,30,"#F0C060")
    c.rect(630,150,650,230,"#F0C060"); c.rect(640,145,644,160,"#8B6914")
    for gx,gy in ((625,230),(645,270),(628,310),(650,240),(635,350)): c.ell(gx,gy,12,10,gc)
    c.ell(652,200,5,4,"#333333")
    # sign
    if not b:                                        # DIFF 3 missing sign
        c.rect(760,300,860,360,"#FFFDE7",6); c.line([(810,360),(810,420)],"#8B6914",5)
        c.rect(762,302,858,358,"#FFD93D",4)
    return c.out(), [(220,355,80),(640,270,65),(810,330,56)]

def scene_bakery(b):
    c = Cv()
    c.rect(0,0,900,600,"#FFF8F0"); c.rect(0,460,900,600,"#E8D0A8"); c.rect(0,460,900,475,"#C8B080")
    # shelves
    for sy in (100,210,320): c.rect(60,sy,580,sy+16,"#8B6914"); c.rect(56,sy,64,420,"#7A5A28"); c.rect(576,sy,584,420,"#7A5A28")
    # bread
    bc2 = "#D4820E" if not b else "#2E86DE"         # DIFF 1 bread color
    for bx in (90,150,210,270): c.ell(bx+30,118,38,28,bc2); c.ell(bx+30,118,30,22,"#E0960A" if not b else "#1A70CC")
    # cake
    if not b:                                        # DIFF 2 missing cake
        c.ell(450,340,60,44,"#FF8B94"); c.rect(394,296,506,340,"#FF8B94"); c.rect(394,284,506,296,"#FFFFFF")
        for cx2 in (420,450,480): c.line([(cx2,284),(cx2,264)],"#FFD93D",4); c.ell(cx2,262,5,8,"#FF4757")
    # sign color
    sc2 = "#FF4757" if not b else "#27AE60"         # DIFF 3 sign color
    c.rect(640,80,850,180,sc2,12); c.rect(644,84,846,176,"#FFFFFF",8)
    c.rect(735,180,755,220,sc2)
    return c.out(), [(180,118,56),(450,310,70),(745,130,70)]

def scene_fishing(b):
    c = Cv()
    c.grad("#87CEEB","#C5E8FA",0,280); c.grad("#2E86C1","#1A5276",280,520); c.rect(0,520,900,600,"#4A7A28")
    cloud(c,200,100,1.0)
    if not b: cloud(c,650,80,0.8)                   # DIFF 1 cloud missing
    # boat
    bc3 = "#E03030" if not b else "#2E86DE"         # DIFF 2 boat color
    c.poly([(300,350),(600,350),(560,420),(340,420)],bc3); c.rect(302,338,598,358,bc3)
    c.rect(422,250,438,352,"#8B6914")
    c.poly([(436,255),(436,348),(510,310)],"#FFFFFF")
    # fisherman
    c.ell(450,290,22,22,"#F5CBA7"); c.rect(432,312,468,355,"#2E86DE")
    c.line([(510,310),(560,380),(560,420),(590,490)],"#555555",4)
    # fish
    fc2 = "#FF8A3D" if not b else "#9B5DE5"         # DIFF 3 fish color
    c.poly([(575,460),(595,445),(595,475)],fc2); c.ell(590,460,24,14,fc2)
    c.ell(606,455,5,5,"#FFFFFF"); c.ell(607,455,3,3,"#333333")
    for fx,fy in ((200,420),(720,380),(800,440)): c.ell(fx,fy,16,10,"#4A90D9")
    return c.out(), [(650,80,66),(385,380,70),(590,460,44)]

def scene_camping(b):
    c = Cv()
    c.grad("#0A0E2E","#1A245A",0,500); c.rect(0,500,900,600,"#2A4A1A")
    # stars
    rnd2 = random.Random(44)
    for _ in range(80): c.ell(rnd2.randint(10,890),rnd2.randint(10,280),rnd2.choice([1,1.5,2]),rnd2.choice([1,1.5,2]),"#FFFFFF")
    # moon
    c.ell(760,100,52,52,"#FFF3A0"); c.ell(776,92,52,52,"#1A245A")
    # tent
    tc2 = "#FF4757" if not b else "#2E86DE"         # DIFF 1 tent color
    c.poly([(350,500),(550,500),(450,330)],tc2); c.poly([(390,500),(510,500),(450,370)],"#C03040" if not b else "#1A70CC")
    c.poly([(410,500),(490,500),(450,400)],"#1A1A3A")
    # campfire
    c.ell(220,490,30,15,"#8B6914"); c.ell(220,490,22,10,"#7A5A10")
    for fl in ((-10,-20,0),(0,-30,0),(10,-20,0),(-5,-15,0)):
        fa = "#FF8A3D" if not b else "#FF4757"
        c.poly([(220+fl[0],490),(220+fl[0]+10,490+fl[1]),(220+fl[0]+20,490)],fa)
    # star cluster
    if not b:                                        # DIFF 2 star cluster missing
        for _ in range(12):
            rr2 = random.Random(_*7+99)
            c.ell(380+rr2.randint(-30,30),120+rr2.randint(-20,20),rr2.choice([2,3]),rr2.choice([2,3]),"#FFFFF0")
    # tree
    for tx2,ty2,th2 in ((660,500,160),(720,480,140)): pine(c,tx2,ty2,th2)
    return c.out(), [(450,415,80),(380,120,55),(220,470,50)]

def scene_treehouse(b):
    c = Cv()
    c.grad("#87CEEB","#D0EEFF",0,300); c.rect(0,300,900,600,"#5DB85A")
    # big tree
    c.rect(430,180,470,580,"#8B5A2B")
    for dx2,dy2,rx2,ry2 in ((450,160,120,100),(380,220,80,70),(520,210,80,70),(450,80,90,80)): c.ell(dx2,dy2,rx2,ry2,"#2D8A3E")
    # treehouse platform
    c.rect(340,230,560,255,"#A07840"); c.rect(345,235,555,250,"#8B6914")
    c.rect(350,160,550,235,"#D4A870"); c.poly([(330,160),(450,90),(570,160)],"#8B4A1A")
    # window color
    wc2 = "#9AD8F5" if not b else "#FFD93D"         # DIFF 1 window color
    c.rect(380,185,430,225,wc2,4); c.rect(470,185,520,225,wc2,4)
    # rope ladder
    if not b:                                        # DIFF 2 rope ladder
        for ry2 in range(255,440,25): c.line([(380,ry2),(380,ry2+20)],"#8B6914",5); c.line([(410,ry2),(410,ry2+20)],"#8B6914",5)
        for ry2 in range(260,440,25): c.line([(380,ry2),(410,ry2)],"#8B6914",4)
    # bird
    brd_c = "#FF8A3D" if not b else "#9B5DE5"       # DIFF 3 bird color
    c.line([(620,140),(640,130),(660,140)],brd_c,6)
    c.ell(660,134,10,8,brd_c); c.ell(666,133,4,3,"#FFD93D"); c.ell(669,132,2,2,"#333333")
    return c.out(), [(450,205,100),(395,375,46),(645,136,44)]

def scene_sunset(b):
    c = Cv()
    c.grad("#FF6B35","#FF4757",0,200); c.grad("#FF8A3D","#FFD93D",200,350)
    c.grad("#1A3A6A","#0A1A3A",350,600)
    # sun
    sc3 = "#FFD93D" if not b else "#FF6B35"         # DIFF 1 sun color
    c.ell(450,280,80,80,sc3)
    for i in range(12):
        a = i*2*math.pi/12
        c.line([(450+int(math.cos(a)*86),280+int(math.sin(a)*86)),(450+int(math.cos(a)*105),280+int(math.sin(a)*105))],sc3,6)
    # water reflection
    rc2 = "#FF8A3D" if not b else "#9B5DE5"         # DIFF 2 reflection color
    for ry2 in range(355,520,18): c.ell(450,ry2,int(80*(1-(ry2-355)/200)),5,rc2)
    # silhouette hills
    c.poly([(0,350),(180,250),(360,310),(0,310)],"#1A1A2A"); c.poly([(540,350),(720,230),(900,310),(900,350)],"#1A1A2A")
    # birds
    n_birds = 5 if not b else 3                     # DIFF 3 bird count
    for i in range(n_birds):
        bx2 = 300+i*60; by2 = 150+i*20
        c.line([(bx2,by2),(bx2+15,by2-8),(bx2+30,by2)],"#1A1A2A",5)
    return c.out(), [(450,280,90),(450,435,70),(560,160,80)]

def scene_flower_shop(b):
    c = Cv()
    c.rect(0,0,900,600,"#FFF8F0"); c.rect(0,500,900,600,"#E0C890"); c.rect(0,490,900,510,"#C8A860")
    c.rect(100,80,800,510,"#F5ECD8"); c.rect(100,80,800,105,"#8B6914")
    # flower buckets
    cols_f = [("#FF4757","#FF8B94"),("#FFD93D","#FFE87A"),("#9B59B6","#C77DFF"),("#2ED573","#7FE9A0"),("#FF8A3D","#FFBA80")]
    for i,(fc3,fl3) in enumerate(cols_f):
        bx3 = 160+i*130
        c.rect(bx3,350,bx3+80,460,"#888888",4); c.ell(bx3+40,350,42,14,"#777777")
        for _ in range(5):
            rr3 = random.Random(i*10+_); fx3=bx3+rr3.randint(10,70); fy3=rr3.randint(300,355)
            c.ell(fx3,fy3,16,16,fc3); c.ell(fx3,fy3,8,8,fl3)
            c.line([(fx3,fy3+16),(fx3+rr3.randint(-8,8),fy3+40)],"#2D8A3E",5)
    # sign
    sign_c = "#E03030" if not b else "#2E86DE"      # DIFF 1 sign color
    c.rect(300,120,600,200,sign_c,8); c.rect(304,124,596,196,"#FFFFFF",6)
    # vase
    if not b:                                        # DIFF 2 vase on counter missing
        c.rect(720,420,780,490,"#4A90D9",6); c.ell(750,420,36,16,"#4A90D9")
        c.ell(750,380,22,22,"#FF4757"); c.ell(750,380,8,8,"#FFFFFF")
    # butterfly
    bfc = "#FF8A3D" if not b else "#9B59B6"         # DIFF 3 butterfly color
    c.ell(820,250,28,20,bfc); c.ell(840,255,20,14,bfc); c.ell(822,268,22,16,bfc); c.ell(840,272,16,12,bfc)
    c.line([(830,254),(832,272)],"#333333",4)
    return c.out(), [(450,160,80),(750,455,52),(830,262,42)]

def scene_toy_room(b):
    c = Cv()
    c.rect(0,0,900,600,"#FFF3E0"); c.rect(0,460,900,490,"#D4B896"); c.rect(0,490,900,600,"#C8A060")
    for i in range(0,900,160): c.rect(i,490,i+140,600,"#E8C880",4)
    # toy blocks
    colors_b = ["#FF4757","#2E86DE","#2ED573","#FFD93D","#9B59B6"]
    for i,bc4 in enumerate(colors_b):
        bx4 = 60+i*160; c.rect(bx4,360,bx4+100,460,bc4,6)
        c.rect(bx4+5,365,bx4+95,455,"#FFFFFF",4)
        c.rect(bx4+30,390,bx4+70,430,bc4,4)
    # rocket toy
    rc3 = "#FF4757" if not b else "#2E86DE"         # DIFF 1 rocket color
    c.rect(820,260,860,400,rc3,12); c.poly([(820,265),(840,215),(860,265)],rc3)
    c.poly([(808,395),(820,375),(820,400)],"#FFD93D"); c.poly([(860,375),(872,395),(860,400)],"#FFD93D")
    c.ell(840,330,18,18,"#9AD8F5"); c.ell(840,328,10,10,"#7BC4E8")
    # teddy bear
    if not b:                                        # DIFF 2 teddy bear missing
        tx2,ty2 = 170,350
        c.ell(tx2,ty2,30,32,"#C8A060"); c.ell(tx2,ty2-30,22,20,"#C8A060")
        c.ell(tx2-26,ty2-18,12,10,"#B09050"); c.ell(tx2+26,ty2-18,12,10,"#B09050")
        c.ell(tx2,ty2-30,10,8,"#D4B870"); c.ell(tx2,ty2-32,4,3,"#333333")
        c.ell(tx2-6,ty2-26,3,3,"#333333"); c.ell(tx2+6,ty2-26,3,3,"#333333")
    # ball color
    ball_c = "#FF8A3D" if not b else "#2ED573"      # DIFF 3 ball color
    c.ell(540,440,38,38,ball_c)
    for i2 in range(4):
        a2 = i2*math.pi/2
        c.ell(540+int(math.cos(a2)*20),440+int(math.sin(a2)*20),12,12,"#FFFFFF" if i2%2==0 else ball_c)
    return c.out(), [(840,308,65),(170,370,55),(540,440,50)]

# ── INTERMEDIATE (4 diffs each) ──────────────────────────────────────────────

def scene_underwater(b):
    c = Cv()
    c.grad("#0A5F9A","#051A3A"); c.rect(0,520,900,600,"#D4C890")
    for cx2,cy2,rx2,ry2 in ((160,560,80,36),(420,550,70,28),(700,565,90,32)): c.ell(cx2,cy2,rx2,ry2,"#C8B870")
    # coral
    cc2 = "#FF4757" if not b else "#FF8A3D"         # DIFF 1 coral color
    for cx3 in (120,160,200):
        for cy3 in range(520,420,-24): c.ell(cx3,cy3,12,12,cc2)
    for cx3 in (680,720):
        for cy3 in range(520,440,-20): c.ell(cx3,cy3,10,10,cc2)
    # seaweed
    for sx in (300,340,380): c.line([(sx,520),(sx+random.Random(sx).randint(-20,20),400),(sx,310)],"#1A8A2A",8)
    # submarine
    sc4 = "#FFD93D" if not b else "#9B59B6"         # DIFF 2 submarine color
    c.ell(450,250,120,50,sc4); c.rect(380,210,520,260,sc4)
    c.ell(400,220,22,22,"#9AD8F5"); c.ell(400,218,14,14,"#7BC4E8")
    c.rect(488,180,502,210,sc4); c.rect(495,180,510,186,sc4)
    # fish school
    fc3 = "#2ED573" if not b else "#FF4757"         # DIFF 3 fish color
    for i3,fx3 in enumerate((550,590,560,600,575)):
        fy3 = 340+i3*18
        c.poly([(fx3-20,fy3),(fx3-32,fy3-10),(fx3-32,fy3+10)],fc3); c.ell(fx3,fy3,22,13,fc3)
        c.ell(fx3+10,fy3-4,5,5,"#FFFFFF"); c.ell(fx3+11,fy3-4,3,3,"#333333")
    # bubbles
    if not b:                                        # DIFF 4 bubble cluster
        for _ in range(10):
            rr4 = random.Random(_*13+55); bx4=rr4.randint(200,350); by4=rr4.randint(80,200)
            c.ell(bx4,by4,rr4.choice([8,12,16]),rr4.choice([8,12,16]),"#BFE9FF","#FFFFFF",3)
    return c.out(), [(160,480,80),(450,235,110),(575,355,80),(275,140,70)]

def scene_pirate(b):
    c = Cv()
    c.grad("#1E8BC3","#0A5F9A",0,350); c.grad("#0A5F9A","#051A3A",350,600)
    for wy in range(320,580,22): c.ell(450,wy,440,7,"#1E9CD7")
    # island
    c.ell(760,440,120,55,"#E8D080"); c.ell(760,440,100,40,"#D4C060")
    palm(c,760,400)
    # ship
    c.poly([(180,320),(620,320),(580,420),(220,420)],"#8B4A1A")
    c.rect(182,308,618,328,"#A05A28")
    c.rect(368,180,382,322,"#8B6914")
    # flag color
    fc4 = "#1A1A1A" if not b else "#FF4757"         # DIFF 1 flag color
    c.rect(382,180,450,230,fc4)
    if not b:
        c.ell(430,195,14,10,"#FFFFFF"); c.ell(406,215,10,8,"#FFFFFF")  # skull
        c.line([(396,218),(418,228)],"#FFFFFF",3); c.line([(414,218),(398,228)],"#FFFFFF",3)
    # cannon
    if not b:                                        # DIFF 2 cannon present
        c.ell(260,330,24,18,"#555555"); c.rect(260,322,340,340,"#444444",6)
    # treasure chest
    tc3 = "#8B6914" if not b else "#2E86DE"         # DIFF 3 chest color
    c.rect(680,400,780,460,tc3,6); c.rect(682,402,778,432,"#A07A1E" if not b else "#4A9ADE",4)
    c.rect(680,428,780,436,"#FFD93D"); c.ell(730,432,12,12,"#FFD93D"); c.ell(730,432,8,8,"#C8A820")
    # seagull
    if not b:                                        # DIFF 4 seagull present
        c.line([(100,180),(120,168),(140,180)],"#FFFFFF",6); c.ell(140,174,10,8,"#FFD93D"); c.ell(146,173,4,3,"#333333")
        c.line([(160,200),(180,190),(200,200)],"#FFFFFF",5)
    return c.out(), [(416,205,52),(280,330,48),(730,432,55),(120,174,52)]

def scene_castle(b):
    c = Cv()
    c.grad("#87CEEB","#C5E8FA",0,320); c.rect(0,320,900,600,"#5DB85A"); c.ell(450,320,470,80,"#6DC56A")
    # castle body
    c.rect(300,120,600,520,"#CCCCCC")
    for tx3 in (300,360,420,480,540): c.rect(tx3,100,tx3+42,120,"#CCCCCC")
    # towers
    for towers_x in (220,580):
        c.rect(towers_x,160,towers_x+100,520,"#BBBBBB")
        for tx4 in (towers_x,towers_x+30,towers_x+60): c.rect(tx4,140,tx4+22,162,"#BBBBBB")
    # flag color
    fc5 = "#FF4757" if not b else "#2E86DE"         # DIFF 1 flag color
    for fl_x in (265,620):
        c.line([(fl_x,140),(fl_x,80)],"#8B6914",5); c.rect(fl_x,80,fl_x+50,110,fc5)
    # gate
    c.poly([(380,520),(380,380),(450,340),(520,380),(520,520)],"#333333")
    c.poly([(390,520),(390,390),(450,355),(510,390),(510,520)],"#2A2A2A")
    # drawbridge
    if not b:                                        # DIFF 2 drawbridge down
        c.rect(394,480,506,520,"#8B6914"); c.line([(380,380),(394,520)],"#8B6914",5); c.line([(510,520),(524,380)],"#8B6914",5)
    # guard
    if not b:                                        # DIFF 3 guard present
        gx5 = 640; gy5 = 440
        c.ell(gx5,gy5-28,16,16,"#F5CBA7"); c.rect(gx5-14,gy5-12,gx5+14,gy5+30,"#444444")
        c.rect(gx5-6,gy5-44,gx5+6,gy5-28,"#555555"); c.ell(gx5,gy5-50,14,10,"#444444")
        c.line([(gx5-14,gy5-6),(gx5-32,gy5+10)],"#888888",5); c.line([(gx5+14,gy5-6),(gx5+22,gy5-40)],"#888888",6)
    cloud(c,160,80,0.9); cloud(c,680,100,0.8)
    return c.out(), [(265+25,95,36),(420,435,70),(640,462,52),(416,100,52)]

def scene_construction(b):
    c = Cv()
    c.grad("#87CEEB","#C5E8FA",0,280); c.rect(0,280,900,600,"#C8B090")
    # building under construction
    for fl in range(4):
        fy5 = 280+fl*60
        c.rect(300,fy5,600,fy5+56,"#E8D0A0"); c.rect(302,fy5+2,598,fy5+54,"#D4BC8C")
        for wx5 in (320,380,440,500,540): c.rect(wx5,fy5+8,wx5+36,fy5+48,"#9AD8F5",4)
    c.rect(596,280,616,520,"#888888"); c.rect(284,280,304,520,"#888888")
    # crane
    cc3 = "#FFD93D" if not b else "#FF4757"         # DIFF 1 crane color
    c.rect(680,180,710,560,"#FFD93D" if not b else "#FF4757")
    c.line([(695,180),(780,100),(780,180)],"#FFD93D" if not b else "#FF4757",12)
    c.line([(695,180),(695,100),(620,100)],"#FFD93D" if not b else "#FF4757",8)
    c.line([(780,180),(780,320)],"#888888",4); c.ell(780,322,12,12,"#555555")
    # blueprint
    bc5 = "#2E86DE" if not b else "#FF4757"         # DIFF 2 blueprint color
    c.rect(60,340,230,440,bc5,6); c.rect(64,344,226,436,"#FFFFFF",4)
    for lx2 in range(74,220,20): c.line([(lx2,344),(lx2,436)],bc5,2)
    for ly2 in range(354,436,20): c.line([(64,ly2),(226,ly2)],bc5,2)
    # worker hat
    wh_c = "#FFD93D" if not b else "#FF4757"        # DIFF 3 worker hat color
    for wx6,wy6 in ((170,280),(200,260)):
        c.ell(wx6,wy6,24,20,"#F5CBA7"); c.ell(wx6,wy6-14,22,10,wh_c)
        c.rect(wx6-14,wy6-20,wx6+14,wy6-14,wh_c)
    # machinery
    if not b:                                        # DIFF 4 machinery present
        c.ell(820,460,45,36,"#888888"); c.ell(820,460,36,28,"#777777"); c.ell(820,460,14,14,"#555555")
        c.rect(804,496,836,560,"#666666",4)
    return c.out(), [(695,330,65),(148,390,80),(185,270,45),(820,478,55)]

def scene_savanna(b):
    c = Cv()
    c.grad("#FF8C42","#FFD93D",0,220); c.grad("#FFD93D","#D4A820",220,380); c.rect(0,380,900,600,"#8B6914")
    c.ell(450,380,480,100,"#A07828")
    # acacia tree
    c.rect(130,250,154,420,"#5A3A10")
    c.rect(118,180,166,200,"#5A3A10")
    for dx3,dy3,rx3,ry3 in ((142,200,80,30),(100,190,42,22),(184,192,42,22),(142,178,50,20)): c.ell(dx3,dy3,rx3,ry3,"#2D7A2A")
    # giraffe
    nc = "#F0C040" if not b else "#FF8A3D"          # DIFF 1 giraffe color
    c.rect(640,220,668,420,"#F0C060"); c.rect(650,120,662,230,nc)
    c.ell(656,112,22,20,nc)
    for sp_x,sp_y in ((645,230),(658,270),(644,310),(660,350),(648,390)): c.ell(sp_x,sp_y,10,8,nc)
    c.ell(658,112,5,4,"#333333"); c.rect(654,105,660,114,nc)
    # zebra
    c.ell(380,390,55,32,"#F5F5F5"); c.ell(410,370,30,26,"#F5F5F5")
    for sz in range(360,430,12): c.ell(380+(sz-360)//3,sz-350,4,8,"#333333")
    if not b:                                        # DIFF 2 zebra stripes visible
        for sz2 in range(5): c.ell(410+sz2*4,380+sz2*4,3,6,"#333333")
    # sun rays
    n_rays3 = 10 if not b else 8                    # DIFF 3 sun ray count
    c.ell(760,80,50,50,"#FFF3A0"); c.ell(760,80,40,40,"#FFD93D")
    for i3 in range(n_rays3):
        a3 = i3*2*math.pi/n_rays3
        c.line([(760+int(math.cos(a3)*44),80+int(math.sin(a3)*44)),(760+int(math.cos(a3)*60),80+int(math.sin(a3)*60))],"#FFD93D",5)
    # bird flock
    if not b:                                        # DIFF 4 bird flock present
        for bx6,by6 in ((320,120),(340,108),(360,118),(380,100)):
            c.line([(bx6,by6),(bx6+12,by6-6),(bx6+24,by6)],"#333333",4)
    return c.out(), [(656,200,80),(390,380,70),(760,80,66),(350,110,65)]

def scene_carnival(b):
    c = Cv()
    c.grad("#1A0A3A","#3A1A6A",0,500); c.rect(0,500,900,600,"#2A1A5A")
    # ferris wheel
    fw_c = "#FF4757" if not b else "#2E86DE"        # DIFF 1 ferris wheel color
    c.ell(450,280,160,160,None,fw_c,10); c.ell(450,280,10,10,fw_c)
    for i4 in range(8):
        a4 = i4*math.pi/4
        cx4,cy4 = 450+int(math.cos(a4)*150),280+int(math.sin(a4)*150)
        c.line([(450,280),(cx4,cy4)],fw_c,4); c.ell(cx4,cy4,20,16,"#FFFDE7")
    c.rect(442,440,458,560,"#888888")
    c.rect(380,560,520,580,"#777777")
    # tent
    tent_p = "#FF8A3D" if not b else "#9B59B6"      # DIFF 2 tent stripe color
    c.poly([(60,500),(160,350),(260,500)],tent_p)
    for ts in range(0,5):
        ty6 = 350+ts*30; tw6 = ts*20
        c.poly([(160-tw6,ty6),(160,350),(160+tw6,ty6)],"#FFFFFF" if ts%2==0 else tent_p)
    # balloons
    bc6 = ["#FF4757","#FFD93D","#2ED573","#2E86DE","#9B59B6"]
    balloon_n = 5 if not b else 4                   # DIFF 3 balloon count
    for i4 in range(balloon_n):
        bx6,by6,bc7 = 650+i4*40,200-i4*20,bc6[i4]
        c.ell(bx6,by6,20,24,bc7); c.line([(bx6,by6+24),(bx6+random.Random(i4).randint(-10,10),by6+80)],"#555555",3)
    # lights
    if not b:                                        # DIFF 4 string lights on
        for lx3 in range(60,840,45): c.ell(lx3,80,8,8,bc6[lx3//45%5])
        for lx3 in range(60,840,45):
            if lx3<800: c.line([(lx3,80),(lx3+45,80)],"#555555",2)
    return c.out(), [(450,280,165),(160,425,80),(700,230,80),(450,80,80)]

def scene_night_city(b):
    c = Cv()
    c.grad("#050A14","#0A1428",0,520); c.rect(0,520,900,600,"#0A0A1A")
    rnd5 = random.Random(55)
    for _ in range(60): c.ell(rnd5.randint(10,890),rnd5.randint(10,200),rnd5.choice([1,1.5]),rnd5.choice([1,1.5]),"#FFFFFF")
    # moon
    mc = "#FFF3A0" if not b else "#C8C8C8"          # DIFF 1 moon color
    c.ell(760,100,52,52,mc); c.ell(776,92,52,52,"#0A1428" if not b else "#1A1A2A")
    # buildings
    bld_cols = ["#141A44","#1A2150","#101638","#1D2457","#0E1535"]
    bld_wins = ["#FFD66B","#FFF3A0","#FFFFFF","#FFE0A0"]
    rnd6 = random.Random(99)
    for bx7 in range(0,900,80):
        bh7 = rnd6.randint(150,350); bc8 = rnd6.choice(bld_cols)
        c.rect(bx7,520-bh7,bx7+72,520,bc8)
        for wy7 in range(520-bh7+15,510,22):
            for wx7 in range(bx7+8,bx7+65,18):
                lit = rnd6.random() < 0.5
                c.rect(wx7,wy7,wx7+10,wy7+14,rnd6.choice(bld_wins) if lit else "#0A0A1A")
    # car lights
    cl_c = "#FF4757" if not b else "#FFD93D"        # DIFF 2 car color
    c.rect(260,530,380,565,cl_c,6); c.rect(275,515,365,538,cl_c,6)
    c.ell(285,568,12,12,"#1A1A1A"); c.ell(355,568,12,12,"#1A1A1A")
    c.ell(260,530,8,8,"#FF8A3D"); c.ell(380,530,8,8,"#FFFFFF")
    # second car
    c.rect(600,535,720,568,"#2E86DE",6); c.rect(615,520,705,542,"#2E86DE",6)
    c.ell(614,571,12,12,"#1A1A1A"); c.ell(706,571,12,12,"#1A1A1A")
    # building light pattern
    if not b:                                        # DIFF 3 antenna light
        c.line([(450,170),(450,80)],"#888888",4); c.ell(450,78,8,8,"#FF4757"); c.ell(450,78,5,5,"#FF0000")
    # reflection
    ref_c = "#FFD66B" if not b else "#555555"       # DIFF 4 street reflection color
    for rx7 in range(50,850,70): c.ell(rx7,540,6,3,ref_c)
    return c.out(), [(760,100,58),(320,545,70),(450,78,28),(450,540,80)]

def scene_hot_air_balloon(b):
    c = Cv()
    c.grad("#87CEEB","#E8F4FC",0,400); c.grad("#2D8A3E","#4AAA5A",400,520); c.rect(0,520,900,600,"#4A7A28")
    # mountains
    c.poly([(0,400),(160,220),(320,380),(0,380)],"#9BB8A8"); c.poly([(580,400),(740,180),(900,340),(900,400)],"#9BB8A8")
    # balloon
    bal_c = "#FF4757" if not b else "#FFD93D"       # DIFF 1 balloon color
    strips = ["#FFFFFF",bal_c,"#FFFFFF",bal_c,"#FFFFFF",bal_c]
    c.ell(450,220,120,140,"#FFFFFF")
    for i5,sc5 in enumerate(strips):
        a5a = -math.pi/2+i5*math.pi/3; a5b = -math.pi/2+(i5+1)*math.pi/3
        pts5 = [(450,220)]+[(450+int(math.cos(-math.pi/2+j*math.pi/180)*120),220+int(math.sin(-math.pi/2+j*math.pi/180)*140)) for j in range(int(math.degrees(a5a)),int(math.degrees(a5b))+1,3)]
        c.poly(pts5,sc5)
    # basket
    basket_c = "#8B6914" if not b else "#555555"    # DIFF 2 basket color
    c.rect(416,348,484,398,basket_c,6)
    c.line([(430,348),(436,360)],"#555555",4); c.line([(464,360),(470,348)],"#555555",4)
    c.line([(450,220),(436,350)],"#555555",4); c.line([(450,220),(464,350)],"#555555",4)
    cloud(c,200,150,0.9)
    if not b: cloud(c,680,100,0.8)                  # DIFF 3 cloud missing
    # bird direction
    bd_x = 1 if not b else -1                       # DIFF 4 bird direction
    bx8 = 300; by8 = 310
    c.line([(bx8,by8),(bx8+bd_x*22,by8-10),(bx8+bd_x*44,by8)],  "#333333",5)
    c.ell(bx8+bd_x*44,by8-2,8,6,"#FFD93D"); c.ell(bx8+bd_x*44+bd_x*8,by8-2,4,3,"#333333")
    return c.out(), [(450,210,135),(450,373,42),(680,100,66),(300,310,55)]

def scene_garden(b):
    c = Cv()
    c.grad("#87CEEB","#D0EEFF",0,300); c.rect(0,300,900,600,"#5DB85A"); c.ell(450,300,480,80,"#6DC56A")
    # hedge maze borders
    for hx in range(100,800,160):
        c.rect(hx,300,hx+120,420,"#1A5A1A"); c.ell(hx+60,300,62,22,"#2A7A2A")
    # fountain
    fh2 = 110 if not b else 65                      # DIFF 1 fountain height
    c.ell(450,480,90,30,"#7EC8E3"); c.ell(450,480,78,24,"#9BD6EB")
    for fa2 in (-0.4,0,0.4,-0.8,0.8):
        c.line([(450,480),(450+int(math.sin(fa2)*35),480-fh2)], "#9BD6EB",8)
        c.ell(450+int(math.sin(fa2)*35),480-fh2,10,10,"#BFE8FF")
    c.ell(450,480,22,22,"#5AAABB")
    # flower beds
    fc6 = "#FF4757" if not b else "#FFD93D"         # DIFF 2 flower color
    for fx6,fy6 in ((140,420),(760,420),(140,490),(760,490)):
        c.ell(fx6,fy6,36,22,"#2D8A3E"); c.ell(fx6,fy6,28,16,fc6); c.ell(fx6,fy6,10,8,"#FFFFFF")
    # bench
    if not b:                                        # DIFF 3 bench present
        c.rect(650,380,780,400,"#8B6914"); c.rect(655,356,775,376,"#8B6914")
        c.rect(658,376,678,430,"#8B6914"); c.rect(752,376,772,430,"#8B6914")
    # butterfly
    bfc2 = "#9B59B6" if not b else "#FF8A3D"        # DIFF 4 butterfly color
    c.ell(220,340,26,18,bfc2); c.ell(240,345,18,12,bfc2); c.ell(222,358,20,14,bfc2); c.ell(240,362,14,10,bfc2)
    c.line([(230,345),(232,362)],"#333333",3)
    return c.out(), [(450,435,90),(150,452,56),(715,390,68),(231,352,38)]

def scene_village(b):
    c = Cv()
    c.grad("#87CEEB","#C5E8FA",0,320); c.rect(0,320,900,600,"#5DB85A"); c.ell(450,320,480,80,"#6DC56A")
    # cobblestone path
    for cx5 in range(380,520,30):
        for cy5 in range(320,600,22): c.ell(cx5+random.Random(cx5+cy5).randint(-8,8),cy5,14,8,"#C8B890")
    # houses
    for hx6,hcol,rwcol in ((80,"#F5E6C8","#C0392B"),(650,"#E8D8C0","#2E86DE")):
        c.rect(hx6,280,hx6+150,420,hcol); c.poly([(hx6-10,280),(hx6+75,200),(hx6+160,280)],rwcol)
        c.rect(hx6+40,320,hx6+110,420,"#5A3A10"); c.ell(hx6+75,370,8,8,"#FFD93D")
        c.rect(hx6+10,290,hx6+50,330,"#9AD8F5",4); c.rect(hx6+100,290,hx6+140,330,"#9AD8F5",4)
    # church
    c.rect(380,250,520,420,"#F5F0E8"); c.poly([(360,250),(450,170),(540,250)],"#C0392B")
    c.rect(434,180,466,250,"#FFFFFF"); c.line([(434,215),(466,215)],"#888888",3); c.line([(450,180),(450,250)],"#888888",3)
    # bell
    bell_c = "#FFD93D" if not b else "#888888"      # DIFF 1 bell color
    c.ell(450,196,14,14,bell_c); c.ell(450,208,10,8,bell_c); c.line([(450,218),(450,228)],"#8B6914",3)
    # well
    c.rect(220,370,290,430,"#C8B090",4); c.ell(255,368,38,14,"#B09070")
    c.rect(226,370,282,382,"#C8B090"); c.rect(240,340,270,372,"#8B6914"); c.line([(240,356),(270,356)],"#8B6914",6)
    # roof color
    roof_c = "#C0392B" if not b else "#2E86DE"      # DIFF 2 left house roof color
    c.poly([(70,280),(155,200),(170,280)],roof_c)
    # flower boxes
    fb_c = "#FF4757" if not b else "#FFD93D"        # DIFF 3 flower box color
    for fbx in (90,110,130):
        c.ell(fbx,310,8,6,"#2D8A3E"); c.ell(fbx,308,5,5,fb_c)
    cloud(c,180,100,0.9); cloud(c,680,80,0.8)
    if not b:                                        # DIFF 4 cloud
        cloud(c,450,120,0.7)
    return c.out(), [(450,196,30),(155,240,56),(110,308,52),(455,100,65)]

# ── EXPERT (5 diffs each) ────────────────────────────────────────────────────

def scene_dinosaur(b):
    c = Cv()
    c.grad("#FF8C42","#D4440A",0,250); c.grad("#D4440A","#8B2200",250,420); c.rect(0,420,900,600,"#2A5A1A")
    for tx7,ty7,th7 in ((80,420,120),(820,420,110),(200,440,90)): c.ell(tx7,ty7,tx7//10+30,20,"#1A4A10"); pine(c,tx7,ty7,th7)
    # volcano
    c.poly([(600,420),(720,160),(840,420)],"#444444"); c.poly([(680,160),(720,100),(760,160)],"#333333")
    lc6 = "#FF4757" if not b else "#FF8A3D"         # DIFF 1 lava color
    c.poly([(700,160),(720,80),(740,160)],"#FF4757" if not b else "#FF8A3D")
    for vy8 in range(80,180,16): c.ell(720,vy8,int((vy8-60)/4)+6,int((vy8-60)/4)+4,lc6)
    # smoke
    if not b:                                        # DIFF 2 volcano smoke
        for sy8 in range(60,20,-12): c.ell(720+random.Random(sy8).randint(-10,10),sy8,16,14,"#888888")
    # dinosaur (T-rex)
    dc2 = "#2D8A3E" if not b else "#FF8A3D"         # DIFF 3 dino color
    c.ell(280,340,65,45,dc2); c.ell(336,308,38,32,dc2)
    c.ell(344,308,15,12,"#FFFFFF"); c.ell(348,308,5,4,"#333333")
    c.rect(246,380,266,440,dc2); c.rect(290,380,310,440,dc2); c.ell(260,440,20,10,dc2); c.ell(302,440,20,10,dc2)
    c.line([(218,340),(165,355),(148,375)],"#2D8A3E" if not b else "#FF8A3D",14)
    for tx8,ty8 in ((346,322),(356,310),(366,322)): c.poly([(tx8,ty8+16),(tx8+5,ty8-6),(tx8+10,ty8+16)],"#FFFFFF")
    # fern
    if not b:                                        # DIFF 4 fern present
        for fa3 in (-0.8,-0.4,0,0.4,0.8):
            fx7=500+int(math.sin(fa3)*50); fy7=440-int(math.cos(fa3)*40)
            c.line([(500,460),(fx7,fy7)],"#1A6A1A",8); c.ell(fx7,fy7,14,8,"#2D8A3E")
    # egg color
    ec2 = "#F5F5DC" if not b else "#FF8B94"         # DIFF 5 egg color
    for ex7,ey7 in ((420,445),(450,448),(440,436)): c.ell(ex7,ey7,20,24,ec2)
    return c.out(), [(720,130,55),(280,330,80),(310,415,52),(500,445,55),(440,443,46)]

def scene_halloween(b):
    c = Cv()
    c.grad("#0A0514","#1A0A2A",0,500); c.rect(0,500,900,600,"#1A0A05")
    rnd7 = random.Random(31)
    for _ in range(50): c.ell(rnd7.randint(10,890),rnd7.randint(10,250),1.5,1.5,"#FFFFFF")
    # moon
    mc2 = "#FFF3A0" if not b else "#FF8A3D"         # DIFF 1 moon color
    c.ell(760,100,65,65,mc2); c.ell(784,86,65,65,"#1A0A2A")
    # pumpkins
    for px9,py9,ps9 in ((280,440,55),(380,448,45),(480,442,52),(200,460,38)):
        c.ell(px9,py9,ps9,int(ps9*0.78),"#FF6B2B"); c.ell(px9,py9,int(ps9*0.82),int(ps9*0.65),"#FF8A3D")
        c.rect(px9-4,py9-int(ps9*0.78)-14,px9+4,py9-int(ps9*0.78),"#2D8A3E")
        # pumpkin face
        for ex8,ey8 in ((px9-16,py9-10),(px9+16,py9-10)): c.poly([(ex8,ey8-8),(ex8-8,ey8+6),(ex8+8,ey8+6)],"#1A0A05")
        c.poly([(px9-14,py9+8),(px9-6,py9+2),(px9+6,py9+2),(px9+14,py9+8),(px9+8,py9+16),(px9,py9+12),(px9-8,py9+16)],"#1A0A05")
    # bats
    n_bats = 6 if not b else 4                      # DIFF 2 bat count
    for i6 in range(n_bats):
        bx9 = 100+i6*110; by9 = 150+random.Random(i6).randint(-40,40)
        c.poly([(bx9,by9),(bx9-25,by9-18),(bx9-10,by9)],"#1A0A2A")
        c.poly([(bx9,by9),(bx9+25,by9-18),(bx9+10,by9)],"#1A0A2A")
        c.ell(bx9,by9-4,8,6,"#333333")
    # ghost
    if not b:                                        # DIFF 3 ghost present
        gx6 = 580; gy6 = 300
        c.ell(gx6,gy6,34,36,"#FFFFFF"); c.rect(gx6-34,gy6,gx6+34,gy6+50,"#FFFFFF")
        c.ell(gx6-20,gy6+50,14,14,"#FFFFFF"); c.ell(gx6,gy6+50,14,14,"#FFFFFF"); c.ell(gx6+20,gy6+50,14,14,"#FFFFFF")
        c.ell(gx6-10,gy6-4,8,8,"#1A0A2A"); c.ell(gx6+10,gy6-4,8,8,"#1A0A2A")
        c.poly([(gx6-10,gy6+12),(gx6+10,gy6+12),(gx6,gy6+22)],"#1A0A2A")
    # candle
    if not b:                                        # DIFF 4 candle lit
        c.rect(696,420,714,480,"#FFFDE7"); c.rect(696,420,714,432,"#FFE5A0")
        c.ell(705,418,6,10,"#FF8A3D"); c.ell(705,412,4,6,"#FFD93D")
    # house silhouette
    c.poly([(60,500),(60,340),(160,260),(260,340),(260,500)],"#0A0514"); c.poly([(50,340),(160,240),(270,340)],"#0A0514")
    c.rect(100,380,130,500,"#FFE9A8")
    return c.out(), [(760,100,70),(280,435,80),(580,320,55),(704,448,30),(160,335,65)]

def scene_christmas(b):
    c = Cv()
    c.grad("#1A3A6A","#2A5A8A",0,350); c.rect(0,350,900,600,"#FFFFFF"); c.ell(450,350,480,80,"#F0F8FF")
    rnd8 = random.Random(25)
    for _ in range(40): c.ell(rnd8.randint(10,890),rnd8.randint(10,200),rnd8.choice([2,3,4]),rnd8.choice([2,3,4]),"#FFFFFF")
    # christmas tree
    for layer,fw8,fy8 in ((0,180,310),(1,140,370),(2,100,420),(3,60,460)):
        c.poly([(450-fw8,fy8+60),(450,fy8),(450+fw8,fy8+60)],"#1A5A1A")
    c.rect(434,480,466,540,"#8B5A2B")
    # star on top
    star_c = "#FFD93D" if not b else "#FF4757"      # DIFF 1 star color
    for sa in range(5):
        a9 = -math.pi/2+sa*4*math.pi/5; b9 = -math.pi/2+(sa+2)*4*math.pi/5
        c.line([(450+int(math.cos(a9)*26),310+int(math.sin(a9)*26)),(450+int(math.cos(b9)*26),310+int(math.sin(b9)*26))],star_c,4)
    c.ell(450,310,14,14,star_c)
    # ornaments
    orn_c = "#FF4757" if not b else "#2ED573"       # DIFF 2 ornament color
    for ox9,oy9 in ((420,370),(480,370),(405,420),(450,415),(495,420),(440,460),(460,460)):
        c.ell(ox9,oy9,10,10,orn_c); c.line([(ox9,oy9-10),(ox9,oy9-16)],"#8B6914",3)
    # snowman
    c.ell(760,420,38,38,"#FFFFFF"); c.ell(760,370,28,28,"#FFFFFF"); c.ell(760,335,20,20,"#FFFFFF")
    for sx2 in (-8,0,8): c.ell(760+sx2,418,5,5,"#555555")
    c.ell(752,368,5,5,"#555555"); c.ell(768,368,5,5,"#555555")
    c.poly([(750,375),(760,384),(770,375)],"#FF8A3D")
    # hat
    hat_c = "#1A1A1A" if not b else "#FF4757"       # DIFF 3 hat color
    c.rect(746,318,774,336,hat_c); c.rect(738,335,782,342,hat_c)
    # gift box
    if not b:                                        # DIFF 4 gift present
        c.rect(130,480,210,540,"#FF4757",6); c.rect(132,482,208,538,"#FF8B94",4)
        c.line([(170,480),(170,540)],"#FFD93D",6); c.line([(130,510),(210,510)],"#FFD93D",6)
        c.ell(170,480,18,14,"#FFD93D")
    # lights on tree
    if not b:                                        # DIFF 5 lights on
        lt_cols = ["#FF4757","#FFD93D","#2ED573","#2E86DE"]
        for lx4,ly4 in ((430,340),(470,340),(415,390),(455,385),(495,390),(405,440),(445,435),(490,440)):
            c.ell(lx4,ly4,7,7,lt_cols[(lx4+ly4)%4])
    return c.out(), [(450,310,32),(450,415,65),(760,328,30),(170,510,48),(450,398,80)]

def scene_robot_factory(b):
    c = Cv()
    c.rect(0,0,900,600,"#2A2A3A"); c.rect(0,500,900,600,"#1A1A2A"); c.rect(0,500,900,514,"#3A3A5A")
    for cx6 in range(50,900,160): c.ell(cx6,500,80,20,"#333344")
    # conveyor belt
    c.rect(100,420,800,470,"#444455"); c.rect(100,420,800,435,"#555566")
    for bx10 in range(100,800,30): c.rect(bx10,420,bx10+26,470,"#555566",4)
    if not b:                                        # DIFF 1 conveyor direction arrow
        for ax10 in range(130,780,60): c.poly([(ax10,452),(ax10+16,444),(ax10+16,460)],  "#66667A")
    else:
        for ax10 in range(130,780,60): c.poly([(ax10+16,452),(ax10,444),(ax10,460)],"#66667A")
    # robot
    rc4 = "#2E86DE" if not b else "#FF4757"         # DIFF 2 robot color
    c.rect(380,250,520,420,"#888899"); c.rect(390,264,510,320,rc4,8)
    c.ell(420,292,22,22,"#9AD8F5"); c.ell(480,292,22,22,"#9AD8F5")
    c.ell(422,292,12,12,"#2E86DE"); c.ell(482,292,12,12,"#2E86DE")
    c.rect(406,328,494,348,"#333344",6)
    c.rect(360,266,382,330,rc4,8); c.rect(518,266,540,330,rc4,8)
    c.rect(392,420,418,500,rc4); c.rect(482,420,508,500,rc4)
    c.rect(380,236,520,254,rc4,10)
    c.rect(430,208,470,236,rc4); c.ell(450,206,22,16,"#9AD8F5"); c.ell(450,206,14,10,"#2E86DE")
    # smoke
    sc6 = "#888888" if not b else "#FF4757"         # DIFF 3 smoke color
    c.rect(820,100,860,460,"#555555"); c.rect(822,102,858,350,"#666666")
    for sy9 in range(80,0,-12): c.ell(840+random.Random(sy9).randint(-8,8),sy9,14,12,sc6)
    # gears
    n_gears = 3 if not b else 2                     # DIFF 4 gear count
    for i7 in range(n_gears):
        gx7 = 130+i7*80; gy7 = 300
        c.ell(gx7,gy7,28,28,"#555555"); c.ell(gx7,gy7,20,20,"#444444"); c.ell(gx7,gy7,8,8,"#666666")
        for ga in range(8): c.ell(gx7+int(math.cos(ga*math.pi/4)*26),gy7+int(math.sin(ga*math.pi/4)*26),6,6,"#555555")
    # sparks
    if not b:                                        # DIFF 5 sparks present
        for _ in range(8):
            rr9=random.Random(_*17+88); sx10=rr9.randint(360,540); sy10=rr9.randint(340,420)
            c.line([(sx10,sy10),(sx10+rr9.randint(-12,12),sy10+rr9.randint(-12,12))],"#FFD93D",3)
    return c.out(), [(450,340,80),(840,40,55),(190,300,70),(450,440,55),(450,380,60)]

def scene_volcano_island(b):
    c = Cv()
    c.grad("#1E8BC3","#0A5F9A",0,350); c.grad("#0A5F9A","#051A3A",350,600)
    for wy10 in range(342,600,22): c.ell(450,wy10,440,7,"#1E9CD7")
    # island
    c.ell(450,420,250,80,"#E8D080"); c.ell(450,420,230,65,"#D4C060")
    # volcano
    c.poly([(330,420),(450,180),(570,420)],"#555544"); c.poly([(430,180),(450,120),(470,180)],"#444433")
    if not b: cloud(c,220,120,0.8)                  # DIFF 1 cloud missing
    # lava streams
    lc7 = "#FF4757" if not b else "#FF8A3D"         # DIFF 2 lava color
    c.poly([(445,180),(440,250),(430,310),(420,380),(440,420),(445,420),(456,420),(460,380),(470,310),(460,250),(455,180)],lc7)
    # palm trees
    n_palms = 3 if not b else 2                     # DIFF 3 palm count
    palm_positions = [(350,390),(550,385),(280,400)]
    for i8 in range(n_palms): palm(c,palm_positions[i8][0],palm_positions[i8][1])
    # bird
    if not b:                                        # DIFF 4 bird present
        c.line([(680,180),(700,170),(720,180)],"#FFFFFF",5); c.ell(718,174,8,6,"#FFD93D")
        c.line([(100,220),(118,210),(136,220)],"#FFFFFF",5)
    # rocks in water
    rc5 = "#666655" if not b else "#2E86DE"         # DIFF 5 rock color
    c.ell(760,440,34,22,rc5); c.ell(780,434,24,16,rc5)
    c.ell(140,448,28,18,rc5); c.ell(156,440,20,14,rc5)
    return c.out(), [(220,120,65),(450,300,80),(420,390,55),(700,174,52),(768,440,45)]

def scene_cave(b):
    c = Cv()
    c.rect(0,0,900,600,"#1A0A05"); c.rect(0,500,900,600,"#2A1A0A")
    # cave ceiling stalactites
    for sx3,sh3 in ((80,120),(160,80),(240,140),(320,100),(420,160),(520,90),(620,130),(720,110),(820,145)):
        c.poly([(sx3-28,0),(sx3+28,0),(sx3,sh3)],"#3A2A1A")
        c.poly([(sx3-20,0),(sx3+20,0),(sx3,sh3-20)],"#4A3A2A")
    # stalagmites
    for sx4,sh4 in ((120,90),(200,70),(360,110),(500,80),(640,100),(760,75),(840,95)):
        c.poly([(sx4-22,600),(sx4+22,600),(sx4,600-sh4)],"#3A2A1A")
    # crystals
    cc4 = "#9B59B6" if not b else "#2E86DE"         # DIFF 1 crystal color
    for cx7,cy7,ch7 in ((200,460,60),(220,470,45),(180,465,50)):
        c.poly([(cx7-14,cy7),(cx7,cy7-ch7),(cx7+14,cy7)],cc4)
        c.poly([(cx7-10,cy7),(cx7,cy7-ch7+15),(cx7+10,cy7)],"#FFFFFF" if not b else "#9AD8F5")
    # water pool
    c.ell(450,540,180,45,"#1E6BA8"); c.ell(450,540,160,36,"#2E8BC8")
    # reflection
    ref_c2 = "#9B59B6" if not b else "#2E86DE"      # DIFF 2 water reflection color
    c.ell(450,540,80,20,ref_c2)
    # bats
    if not b:                                        # DIFF 3 bats present
        for bx11,by11 in ((300,80),(320,60),(500,90),(480,70)):
            c.poly([(bx11,by11),(bx11-16,by11-12),(bx11-5,by11)],"#2A1A05")
            c.poly([(bx11,by11),(bx11+16,by11-12),(bx11+5,by11)],"#2A1A05")
    # explorer
    c.ell(650,380,22,22,"#F5CBA7"); c.rect(632,402,668,460,"#2E86DE")
    c.rect(628,380,636,406,"#2E86DE"); c.rect(664,380,672,406,"#2E86DE")
    c.rect(640,460,652,500,"#1A1A5A"); c.rect(654,460,666,500,"#1A1A5A")
    hlt_c = "#FFD93D" if not b else "#FF4757"       # DIFF 4 helmet light color
    c.ell(650,370,20,16,"#555555"); c.ell(650,370,10,8,hlt_c)
    c.line([(650,378),(720,420)],"#FFD93D" if not b else "#FF4757",8)
    # stalactite count
    if b:                                            # DIFF 5 extra stalactite
        c.poly([(460,0),(500,0),(480,180)],"#3A2A1A"); c.poly([(466,0),(494,0),(480,160)],"#4A3A2A")
    return c.out(), [(200,480,65),(450,540,80),(400,70,80),(650,374,42),(480,90,56)]

def scene_waterfall_sc(b):
    c = Cv()
    c.grad("#87CEEB","#C5E8FA",0,220); c.grad("#2D8A3E","#4AAA5A",220,440); c.rect(0,440,900,600,"#4A7A28")
    # background trees
    for tx9,ty9,th9 in ((60,440,160),(160,420,180),(700,430,170),(800,415,160)): pine(c,tx9,ty9,th9)
    # cliff
    c.rect(220,0,440,460,"#8B7A6A"); c.rect(224,4,436,456,"#9A8A7A")
    # waterfall
    ww = 90 if not b else 55                        # DIFF 1 waterfall width
    for wx11 in range(230,230+ww,8):
        c.line([(wx11,0),(wx11+random.Random(wx11).randint(-4,4),430)],"#9BD6EB",5)
    c.ell(280,445,ww//2,20,"#7EC8E3")
    # rocks
    rc6 = "#666655" if not b else "#FF8A3D"         # DIFF 2 rock color
    c.ell(360,460,40,24,rc6); c.ell(380,452,30,18,rc6)
    c.ell(560,468,36,20,rc6); c.ell(548,460,26,16,rc6)
    # rainbow
    if not b:                                        # DIFF 3 rainbow present
        for ri,rc_r in enumerate(["#FF4757","#FF8A3D","#FFD93D","#2ED573","#2E86DE","#9B59B6"]):
            c.ell(280,445,70+ri*14,30+ri*8,None,rc_r,5)
    # birds
    n_birds2 = 4 if not b else 2                    # DIFF 4 bird count
    for i9 in range(n_birds2):
        bx12 = 550+i9*55; by12 = 120+i9*25
        c.line([(bx12,by12),(bx12+14,by12-7),(bx12+28,by12)],"#555555",5)
    # deer at water
    if not b:                                        # DIFF 5 deer present
        dx2,dy2 = 680,460
        c.ell(dx2,dy2,30,20,"#D2691E"); c.ell(dx2+34,dy2-20,18,16,"#D2691E")
        c.line([(dx2+28,dy2-32),(dx2+22,dy2-56),(dx2+16,dy2-68)],"#8B4513",5)
        c.line([(dx2+28,dy2-32),(dx2+34,dy2-56),(dx2+40,dy2-68)],"#8B4513",5)
        c.ell(dx2+42,dy2-24,5,4,"#333333")
        for dl in (-14,-4,10,20): c.rect(dx2+dl,dy2+18,dx2+dl+10,dy2+56,"#C8702E")
    return c.out(), [(280,440,80),(370,460,54),(280,380,90),(620,145,80),(680,460,56)]

# ── EXTRA BEGINNER (3 more → 18 total Beginner) ──────────────────────────────

def scene_aquarium(b):
    c = Cv()
    c.grad("#0A2A4A","#0E3A6A",0,460); c.rect(0,460,900,600,"#2A1A0A")
    c.rect(80,60,820,460,"#0E4A7A",6); c.rect(84,64,816,456,"#0A3A6A",4)
    for bx in range(80,820,80): c.ell(bx+40,460,42,14,"#C8B870")
    # big fish color
    fc = "#FF8A3D" if not b else "#9B59B6"            # DIFF 1 big fish color
    c.ell(450,250,80,46,fc); c.poly([(370,250),(340,220),(340,280)],fc)
    c.ell(530,235,16,16,"#FFFFFF"); c.ell(532,235,8,8,"#333333")
    # coral decoration
    cc = "#FF4757" if not b else "#2ED573"             # DIFF 2 coral color
    for cx in (160,200,240):
        for cy in range(430,340,-20): c.ell(cx,cy,10,10,cc)
    # jellyfish
    if not b:                                          # DIFF 3 jellyfish present
        jx,jy = 680,160
        c.ell(jx,jy,38,28,"#C77DFF"); c.ell(jx,jy,30,22,"#FFFFFF")
        for jt in (-20,-8,8,20): c.line([(jx+jt,jy+28),(jx+jt+random.Random(jt).randint(-8,8),jy+80)],"#C77DFF",4)
    cloud_col = "#7EC8E3"
    for bub in range(5): c.ell(300+bub*60,100+bub*20,8,8,cloud_col)
    return c.out(), [(450,250,88),(200,390,60),(680,160,56)]

def scene_fire_station(b):
    c = Cv()
    c.grad("#87CEEB","#C5E8FA",0,280); c.rect(0,280,900,600,"#C8B090"); c.rect(0,280,900,296,"#A09080")
    # fire station building
    c.rect(220,120,680,520,"#E8352A"); c.rect(222,122,678,518,"#D4221A")
    c.rect(220,100,680,120,"#FFFFFF")
    # garage doors
    for gx in (240,420):
        c.rect(gx,320,gx+150,480,"#CCCCCC",8); c.rect(gx+2,322,gx+148,478,"#BBBBBB",4)
        for gy in range(330,478,22): c.line([(gx+2,gy),(gx+148,gy)],"#AAAAAA",3)
    # fire truck
    tc = "#FF4757" if not b else "#2E86DE"             # DIFF 1 truck color
    c.rect(260,340,540,470,tc,8); c.rect(260,340,380,400,tc,6)
    c.ell(305,470,30,30,"#333333"); c.ell(305,470,18,18,"#AAAAAA"); c.ell(495,470,30,30,"#333333"); c.ell(495,470,18,18,"#AAAAAA")
    c.ell(360,370,22,20,"#9AD8F5"); c.ell(360,370,14,14,"#7BC4E8")
    # hose reel
    if not b:                                          # DIFF 2 hose reel present
        c.ell(680,380,38,38,"#FF4757"); c.ell(680,380,28,28,"#CC2222"); c.ell(680,380,10,10,"#888888")
    # sign
    sc = "#FFFFFF" if not b else "#FFD93D"             # DIFF 3 sign color
    c.rect(300,110,600,140,"#CC2211",6); c.rect(302,112,598,138,"#FFFFFF",4)
    return c.out(), [(400,405,80),(680,380,46),(450,125,56)]

def scene_ice_cream_shop(b):
    c = Cv()
    c.rect(0,0,900,600,"#FFF0F0"); c.rect(0,500,900,600,"#F0C8A0"); c.rect(0,490,900,510,"#E0A880")
    c.rect(100,80,800,510,"#FFF5F0"); c.rect(100,80,800,105,"#FF8B94")
    # ice cream display case
    c.rect(140,320,760,420,"#CCCCCC",6); c.rect(142,322,758,418,"#FFFFFF",4)
    flavors = [("#FF8B94","#FFB3BC"),("#D4A0D4","#E8C0E8"),("#98FB98","#B8FFB8"),
               ("#87CEEB","#A8E0FF"),("#FFD700","#FFE87A")]
    for i,(fc2,fl) in enumerate(flavors):
        bx = 165+i*120
        c.ell(bx+40,340,40,36,fc2); c.ell(bx+40,340,32,28,fl)
    # waffle cone
    wc = "#D4820E" if not b else "#FF4757"             # DIFF 1 cone color
    c.poly([(430,420),(500,420),(465,500)],wc)
    c.ell(465,415,40,36,"#FFD93D"); c.ell(465,398,36,32,"#FF8B94"); c.ell(465,383,30,28,"#C77DFF")
    # sign
    sign_c = "#FF4757" if not b else "#2E86DE"         # DIFF 2 sign color
    c.rect(300,120,600,200,sign_c,8); c.rect(304,124,596,196,"#FFFFFF",6)
    # cat on counter
    if not b:                                          # DIFF 3 cat missing
        cx2,cy2 = 720,320
        c.ell(cx2,cy2+20,24,18,"#D4A060"); c.ell(cx2,cy2,18,16,"#D4A060")
        c.ell(cx2-10,cy2-10,5,8,"#D4A060"); c.ell(cx2+10,cy2-10,5,8,"#D4A060")
        c.ell(cx2-5,cy2,3,3,"#333333"); c.ell(cx2+5,cy2,3,3,"#333333")
        c.ell(cx2,cy2+4,5,3,"#FF8B94")
    return c.out(), [(465,440,80),(450,160,80),(720,315,40)]

# ── EXTRA INTERMEDIATE (3 more → 18 total Intermediate) ─────────────────────

def scene_airport(b):
    c = Cv()
    c.grad("#87CEEB","#C5E8FA",0,320); c.rect(0,320,900,600,"#9A9A8A"); c.rect(0,320,900,340,"#AAAAAA")
    for lx in range(0,900,80): c.line([(lx,330),(lx+40,330)],"#FFFF00",5)
    # airplane color
    pc = "#FFFFFF" if not b else "#2E86DE"             # DIFF 1 plane color
    c.ell(450,250,160,38,pc); c.ell(600,268,30,16,pc); c.ell(300,268,30,16,pc)
    c.poly([(500,250),(560,250),(530,218)],pc); c.poly([(400,250),(340,250),(370,218)],pc)
    c.rect(420,246,480,268,pc); c.ell(432,257,14,12,"#9AD8F5",4)
    c.ell(457,257,14,12,"#9AD8F5",4); c.ell(480,257,14,12,"#9AD8F5",4)
    # control tower
    c.rect(740,160,800,440,"#D4C8B0"); c.rect(720,155,820,180,"#C8BCAA"); c.ell(760,165,30,16,"#9AD8F5",4)
    # luggage
    lc = "#FF8A3D" if not b else "#9B59B6"             # DIFF 2 luggage color
    for lx2 in (100,150,200): c.rect(lx2,370,lx2+40,410,lc,6); c.rect(lx2+6,372,lx2+34,384,lc,4)
    # baggage truck
    if not b:                                          # DIFF 3 baggage truck present
        c.rect(80,380,240,430,"#FFD93D",6); c.rect(84,384,236,428,"#F0C820",4)
        c.ell(100,432,16,16,"#333333"); c.ell(220,432,16,16,"#333333")
    # runway lights
    n_lights = 6 if not b else 4                       # DIFF 4 runway light count
    for i2 in range(n_lights): c.ell(100+i2*120,448,8,8,"#FF4757")
    return c.out(), [(450,250,80),(150,390,70),(160,410,65),(450,448,80)]

def scene_space_station(b):
    c = Cv()
    c.rect(0,0,900,600,"#030810")
    rnd_sp = random.Random(77)
    for _ in range(80): c.ell(rnd_sp.randint(0,900),rnd_sp.randint(0,600),rnd_sp.choice([1,1.5,2]),rnd_sp.choice([1,1.5,2]),"#FFFFFF")
    # earth
    c.ell(820,520,120,120,"#2E86DE"); c.ell(830,510,120,120,"#0A5F9A")
    c.ell(790,480,32,22,"#2ED573"); c.ell(830,540,42,28,"#2ED573")
    # space station body
    c.rect(360,220,540,320,"#CCCCCC",8); c.rect(364,224,536,316,"#BBBBBB",4)
    # solar panels
    sp_c = "#2E86DE" if not b else "#FF4757"           # DIFF 1 solar panel color
    c.rect(180,250,364,290,sp_c,4); c.rect(536,250,720,290,sp_c,4)
    for px in range(192,364,24): c.line([(px,250),(px,290)],sp_c,2)
    for px in range(548,720,24): c.line([(px,250),(px,290)],sp_c,2)
    # airlock
    c.ell(450,270,38,38,"#999999"); c.ell(450,270,28,28,"#AAAAAA"); c.ell(450,270,12,12,"#9AD8F5")
    # astronaut
    if not b:                                          # DIFF 2 astronaut present
        ax,ay = 300,160
        c.ell(ax,ay,22,22,"#FFFFFF"); c.ell(ax,ay,16,16,"#9AD8F5"); c.ell(ax,ay,8,8,"#333333")
        c.ell(ax,ay+30,20,22,"#CCCCCC"); c.ell(ax-16,ay+28,8,18,"#CCCCCC"); c.ell(ax+16,ay+28,8,18,"#CCCCCC")
        c.line([(ax,ay+52),(ax+30,ay+100)],"#FFD93D",4)
    # antenna color
    ant_c = "#FF4757" if not b else "#2ED573"          # DIFF 3 antenna color
    c.line([(450,224),(450,170)],"#AAAAAA",6); c.ell(450,168,10,10,ant_c)
    # meteor
    if not b:                                          # DIFF 4 meteor present
        c.ell(120,460,24,14,"#8B7A6A"); c.line([(144,460),(200,420)],"#FF8A3D",8)
    return c.out(), [(450,270,100),(300,160,52),(450,168,24),(160,452,52)]

def scene_music_hall(b):
    c = Cv()
    c.rect(0,0,900,600,"#1A1428"); c.rect(0,520,900,600,"#2A1A3A"); c.rect(0,520,900,536,"#3A2A4A")
    # stage
    c.ell(450,480,440,100,"#3A2A1A"); c.ell(450,480,420,86,"#4A3A2A")
    c.rect(220,220,680,480,"#2A1A14"); c.rect(222,222,678,478,"#1E140E")
    # curtains
    cc2 = "#8B0000" if not b else "#2E86DE"            # DIFF 1 curtain color
    c.poly([(180,100),(280,100),(300,480),(200,480)],cc2)
    c.poly([(620,100),(720,100),(700,480),(600,480)],cc2)
    # piano
    c.rect(290,350,500,480,"#1A1A1A",6); c.rect(295,355,495,475,"#333333",4)
    for kx in range(300,490,20): c.rect(kx,360,kx+16,420,"#FFFFFF",3)
    for kx in range(310,490,20): c.rect(kx,360,kx+12,398,"#111111",3)
    # spotlight
    sl_c = "#FFD93D" if not b else "#FF4757"           # DIFF 2 spotlight color
    c.poly([(450,80),(380,340),(520,340)],sl_c)
    c.ell(450,80,24,16,sl_c)
    # musician
    if not b:                                          # DIFF 3 musician present
        mx2,my2 = 380,370
        c.ell(mx2,my2-24,16,16,"#F5CBA7"); c.rect(mx2-14,my2-8,mx2+14,my2+32,"#1A0A2A")
        c.rect(mx2-24,my2-2,mx2-14,my2+16,"#1A0A2A"); c.rect(mx2+14,my2-2,mx2+24,my2+16,"#1A0A2A")
    # stars on ceiling
    n_stars2 = 12 if not b else 8                      # DIFF 4 star count
    rnd_mh = random.Random(63)
    for _ in range(n_stars2): c.ell(rnd_mh.randint(220,680),rnd_mh.randint(100,220),4,4,"#FFFFF0")
    return c.out(), [(450,210,120),(395,415,80),(450,80,30),(450,160,100)]

# ── EXTRA EXPERT (3 more → 15 total Expert) ──────────────────────────────────

def scene_ancient_ruins(b):
    c = Cv()
    c.grad("#D4A050","#A07828",0,320); c.grad("#A07828","#8B6914",320,500); c.rect(0,500,900,600,"#2A4A1A")
    for tx in range(0,900,120): c.ell(tx+60,500,38,14,"#2D6A2A")
    # large columns
    for col_x in (120,300,600,780):
        c.rect(col_x-24,160,col_x+24,480,"#D4C8A0"); c.rect(col_x-20,164,col_x+20,476,"#C8BC94")
        c.rect(col_x-32,152,col_x+32,172,"#D8CCA8"); c.rect(col_x-32,468,col_x+32,488,"#D8CCA8")
        for gy2 in range(170,468,24): c.line([(col_x-18,gy2),(col_x+18,gy2)],"#B8AC88",2)
    # broken column
    if not b:                                          # DIFF 1 broken column piece
        c.rect(456,380,520,460,"#D4C8A0"); c.rect(458,382,518,458,"#C8BC94")
    # hieroglyphics color
    hc = "#8B4A14" if not b else "#2E86DE"             # DIFF 2 hieroglyphic color
    for hx in range(140,280,28): c.ell(hx,300,8,10,hc); c.ell(hx,330,6,8,hc)
    # vines
    vc = "#2D8A3E" if not b else "#FF4757"             # DIFF 3 vine color
    for vx2 in (120,300,600):
        for vy2 in range(160,460,30): c.ell(vx2+random.Random(vx2+vy2).randint(-16,16),vy2,8,8,vc)
    # treasure urn
    uc = "#D4820E" if not b else "#9B59B6"             # DIFF 4 urn color
    c.ell(450,420,34,42,uc); c.ell(450,380,28,16,uc); c.rect(430,420,470,460,uc)
    c.ell(450,462,38,14,uc)
    # eagle
    if not b:                                          # DIFF 5 eagle present
        ex2,ey2 = 650,120
        c.ell(ex2,ey2,22,16,"#8B6914"); c.ell(ex2+14,ey2-8,14,12,"#D4A020")
        c.line([(ex2-18,ey2+6),(ex2-50,ey2-10),(ex2-14,ey2+6)],"#8B6914",8)
        c.line([(ex2+18,ey2+6),(ex2+50,ey2-10),(ex2+14,ey2+6)],"#8B6914",8)
    return c.out(), [(480,420,55),(210,315,80),(360,320,80),(450,418,54),(650,118,56)]

def scene_deep_sea(b):
    c = Cv()
    c.grad("#030818","#050C22",0,600)
    rnd_ds = random.Random(88)
    for _ in range(30): c.ell(rnd_ds.randint(0,900),rnd_ds.randint(0,600),rnd_ds.choice([2,3]),rnd_ds.choice([2,3]),"#101840")
    c.rect(0,540,900,600,"#0A0A14")
    # giant clam
    cc3 = "#C77DFF" if not b else "#2E86DE"            # DIFF 1 clam color
    c.ell(200,560,80,38,cc3); c.ell(200,550,70,28,"#E0A0FF" if not b else "#7EC8E3")
    # anglerfish
    ac2 = "#2E4A8A" if not b else "#1A6A3A"            # DIFF 2 anglerfish body color
    c.ell(450,320,80,55,ac2); c.ell(510,300,42,36,ac2)
    for tx4 in range(400,490,16): c.poly([(tx4,275),(tx4+8,260),(tx4+16,275)],"#FFFFFF")
    c.ell(516,296,14,14,"#FFFFFF"); c.ell(518,296,8,8,"#333333")
    c.line([(510,275),(510,230),(530,215)],"#444444",5); c.ell(530,213,10,10,"#FFD93D"); c.ell(530,213,6,6,"#FFFFFF")
    # bioluminescent orbs
    n_orbs = 8 if not b else 5                         # DIFF 3 orb count
    orb_c = "#2ED573" if not b else "#9B59B6"
    rnd_orbs = random.Random(44)
    for _ in range(n_orbs):
        ox,oy = rnd_orbs.randint(60,840),rnd_orbs.randint(60,460)
        c.ell(ox,oy,14,14,orb_c); c.ell(ox,oy,8,8,"#FFFFFF")
    # kraken tentacle
    if not b:                                          # DIFF 4 tentacle present
        for ti in range(8):
            tx5 = 740+int(math.sin(ti*0.5)*20); ty5 = 100+ti*40
            c.ell(tx5,ty5,14,10,"#4A1A3A"); c.ell(tx5,ty5+6,8,6,"#8B3A6A")
    # diver light
    dl_c = "#FFD93D" if not b else "#FF4757"           # DIFF 5 diver light color
    c.ell(100,200,24,24,"#333355"); c.ell(100,200,16,16,"#444466")
    c.ell(100,200,8,8,dl_c); c.line([(100,224),(70,320)],"#555555",8)
    c.ell(70,340,22,30,"#555566"); c.ell(70,340,14,22,"#444455")
    return c.out(), [(200,545,80),(450,310,88),(600,250,120),(760,220,70),(100,200,36)]

def scene_thunderstorm(b):
    c = Cv()
    c.grad("#0A0A14","#1A1A2A",0,300); c.grad("#1A1A2A","#2A2A3A",300,500); c.rect(0,500,900,600,"#1A1428")
    # storm clouds
    for cx8 in range(0,900,120):
        cy8 = 80+random.Random(cx8).randint(-20,20)
        c.ell(cx8+60,cy8,80,55,"#2A2A3A"); c.ell(cx8+30,cy8-10,60,46,"#333344"); c.ell(cx8+90,cy8-5,65,48,"#2E2E3E")
    # lightning bolt
    lc2 = "#FFD93D" if not b else "#FFFFFF"            # DIFF 1 lightning color
    c.poly([(460,120),(440,240),(455,240),(420,400),(480,230),(462,230),(490,120)],lc2)
    # rain direction
    rain_ang = 10 if not b else -10                    # DIFF 2 rain angle
    for rx in range(0,900,18):
        ry2 = random.Random(rx).randint(0,500)
        x2 = rx + rain_ang; c.line([(rx,ry2),(x2,ry2+40)],"#4A6A8A",3)
    # flooded street
    c.rect(0,500,900,600,"#1A2A3A"); c.rect(0,500,900,516,"#2A3A4A")
    # puddle reflections
    ref_c3 = "#FFD93D" if not b else "#4A6A8A"         # DIFF 3 puddle reflection color
    for px2 in (200,450,700): c.ell(px2,540,38,12,ref_c3)
    # house silhouette
    c.poly([(60,500),(60,340),(160,260),(260,340),(260,500)],"#0A0A14")
    c.poly([(50,340),(160,240),(270,340)],"#0A0A14")
    # window
    wn_c = "#FFE9A8" if not b else "#555555"           # DIFF 4 window light
    c.rect(100,380,130,420,wn_c)
    # second lightning bolt
    if not b:                                          # DIFF 5 second bolt present
        c.poly([(220,100),(205,190),(215,190),(190,310),(235,185),(218,185),(238,100)],lc2)
    return c.out(), [(455,260,110),(450,540,80),(110,400,44),(280,540,120),(215,205,70)]
