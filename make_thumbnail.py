"""
EagleEyePuzzles — Episode 1 thumbnail generator.
YouTube thumbnail: 1280×720 px
Output: eagleeyepuzzles_thumb_ep01.png
"""
import math, random
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H = 1280, 720
S = 2   # 2× supersampling
RW, RH = W*S, H*S

img  = Image.new("RGB", (RW, RH), (6, 8, 24))
draw = ImageDraw.Draw(img, "RGBA")

def sc(v): return int(v * S)
def col(h, a=255):
    h = h.lstrip("#")
    return (int(h[0:2],16), int(h[2:4],16), int(h[4:6],16), a)
def lerp(c1, c2, t):
    return tuple(int(c1[i]+(c2[i]-c1[i])*t) for i in range(len(c1)))

# ── 1. Background gradient ────────────────────────────────────────────────────
for y in range(RH):
    t = y/RH
    c = lerp((10,14,45,255),(3,5,16,255), t)
    draw.line([(0,y),(RW,y)], fill=c[:3])

# ── 2. Stars ──────────────────────────────────────────────────────────────────
prng = random.Random(99)
for _ in range(200):
    sx=prng.randint(0,RW); sy=prng.randint(0,RH//2)
    ss=prng.uniform(1,3); sa=prng.randint(40,140)
    draw.ellipse((sx-ss,sy-ss,sx+ss,sy+ss), fill=(255,255,255,sa))

# ── helpers for drawing the mini-scene ───────────────────────────────────────
def mini_scene(canvas, draw2, ox, oy, pw, ph, b_version):
    """Draw a simplified country scene inside a panel at (ox,oy) size pw×ph."""
    # sky
    for y2 in range(ph):
        t2 = y2/ph
        c2 = lerp((100,180,255,255),(170,220,255,255), t2*0.6)
        draw2.line([(ox,oy+y2),(ox+pw,oy+y2)], fill=c2[:3])
    # ground
    gy = oy + int(ph*0.60)
    for y2 in range(gy, oy+ph):
        t2 = (y2-gy)/(oy+ph-gy)
        c2 = lerp((80,160,60,255),(50,110,35,255), t2)
        draw2.line([(ox,y2),(ox+pw,y2)], fill=c2[:3])
    # path
    px0=ox+int(pw*0.42); px1=ox+int(pw*0.58)
    draw2.polygon([(px0,oy+ph),(px1,oy+ph),(ox+int(pw*0.52),gy)],
                  fill=(200,170,110,220))

    def ell(cx,cy,rx,ry,fc):
        draw2.ellipse((ox+cx-rx, oy+cy-ry, ox+cx+rx, oy+cy+ry), fill=fc)
    def rect(x0,y0,x1,y1,fc,r=0):
        if r:
            draw2.rounded_rectangle((ox+x0,oy+y0,ox+x1,oy+y1),radius=r,fill=fc)
        else:
            draw2.rectangle((ox+x0,oy+y0,ox+x1,oy+y1),fill=fc)

    # sun
    sx=int(pw*0.78); sy=int(ph*0.14)
    ell(sx,sy,22,22,(255,230,50,255))
    n_rays = 8 if not b_version else 6
    for i in range(n_rays):
        a=i*2*math.pi/n_rays
        draw2.line([(ox+sx+int(24*math.cos(a)),oy+sy+int(24*math.sin(a))),
                    (ox+sx+int(34*math.cos(a)),oy+sy+int(34*math.sin(a)))],
                   fill=(255,220,40,220), width=sc(1)//S+1)

    # cloud (missing in B version = diff 3)
    if not b_version:
        for cx2,cy2,rx2,ry2 in [(int(pw*0.25),int(ph*0.18),30,16),
                                  (int(pw*0.3),int(ph*0.14),22,14),
                                  (int(pw*0.2),int(ph*0.16),18,12)]:
            ell(cx2,cy2,rx2,ry2,(255,255,255,240))

    # house
    hx=int(pw*0.18); hy=int(ph*0.42)
    rect(hx,hy,hx+70,hy+55,(220,200,170,255))
    # roof color (diff 1)
    roof_col = (200,60,50,255) if not b_version else (60,100,200,255)
    draw2.polygon([(ox+hx-6,oy+hy),(ox+hx+35,oy+hy-32),(ox+hx+76,oy+hy)],
                  fill=roof_col)
    # door
    rect(hx+28,hy+30,hx+46,hy+55,(120,70,40,255),2)
    # window
    rect(hx+8,hy+12,hx+24,hy+28,(160,220,255,230),2)

    # big tree
    tx=int(pw*0.62); ty=int(ph*0.56)
    rect(tx-5,ty-50,tx+5,ty+5,(100,60,30,255))
    tree_col = (40,170,70,255) if not b_version else (40,170,70,255)
    ell(tx,ty-50,28,22,tree_col)
    ell(tx,ty-72,22,18,tree_col)
    ell(tx-14,ty-60,16,14,tree_col)
    ell(tx+14,ty-60,16,14,tree_col)

    # fence
    for fi in range(5):
        fx=int(pw*0.32)+fi*18
        rect(fx,int(ph*0.60),fx+6,int(ph*0.72),(230,210,180,255),2)
    rect(int(pw*0.32),int(ph*0.63),int(pw*0.32)+86,int(ph*0.66),(230,210,180,255))

    # flower patch (color = diff 2)
    fc2 = (255,80,120,255) if not b_version else (255,200,40,255)
    for fi,(fx,fy) in enumerate([(int(pw*0.78),int(ph*0.63)),
                                   (int(pw*0.82),int(ph*0.60)),
                                   (int(pw*0.74),int(ph*0.65))]):
        ell(fx,fy,8,8,(80,160,50,255))
        ell(fx,fy,5,5,fc2)

# ── 3. Panel frames ───────────────────────────────────────────────────────────
PAD  = sc(16)
PTOP = sc(175)         # top of panels
PH   = sc(400)         # panel height
PW   = sc(390)         # panel width  (narrower to leave room for text)
GAP  = sc(20)          # gap between panels
P_LEFT  = PAD
P_RIGHT = PAD + PW + GAP
PR   = sc(16)          # corner radius

# Panel glow
for panel_x in [P_LEFT, P_RIGHT]:
    glow2 = Image.new("RGBA",(RW,RH),(0,0,0,0))
    gd2   = ImageDraw.Draw(glow2)
    for expand, aa in [(sc(30),18),(sc(20),35),(sc(10),60)]:
        gd2.rounded_rectangle((panel_x-expand, PTOP-expand,
                                panel_x+PW+expand, PTOP+PH+expand),
                               radius=PR+expand, fill=(255,200,30,aa))
    img.paste(Image.alpha_composite(Image.new("RGBA",(RW,RH),(0,0,0,0)),glow2).convert("RGB"),
              mask=glow2.split()[3])

# Draw scene into each panel via sub-image (clean clipping)
for is_b, px_panel in [(False, P_LEFT),(True, P_RIGHT)]:
    sub = Image.new("RGB",(PW,PH),(20,30,80))
    sd  = ImageDraw.Draw(sub, "RGBA")
    mini_scene(sub, sd, 0, 0, PW, PH, is_b)
    # paste with rounded mask
    mask_p = Image.new("L",(PW,PH),0)
    ImageDraw.Draw(mask_p).rounded_rectangle((0,0,PW,PH),radius=PR,fill=255)
    img.paste(sub, (px_panel, PTOP), mask=mask_p)
    # gold border
    draw.rounded_rectangle((px_panel, PTOP, px_panel+PW, PTOP+PH),
                            radius=PR, outline=col("#F0B830",220), width=sc(4))

# ── 4. Difference circles on RIGHT panel ─────────────────────────────────────
# Show 2 circles teasing differences (roof, flowers)
diff_circles = [
    (int(468*0.21), int(380*0.47), 44, True),   # roof
    (int(468*0.79), int(380*0.63), 36, True),   # flowers
    (int(468*0.26), int(380*0.17), 38, False),  # cloud (hidden = ?)
]
for dx, dy, dr, found in diff_circles:
    cx2 = P_RIGHT + sc(dx); cy2 = PTOP + sc(dy); dr2 = sc(dr)
    if found:
        for w2,aa2 in [(sc(5),255),(sc(3),160),(sc(1),80)]:
            draw.ellipse((cx2-dr2,cy2-dr2,cx2+dr2,cy2+dr2),
                         outline=(255,50,50,aa2), width=w2)
        # tick mark inside
        draw.line([(cx2-sc(10),cy2),(cx2-sc(4),cy2+sc(8)),(cx2+sc(10),cy2-sc(8))],
                  fill=(255,80,80,230), width=sc(3))
    else:
        # pulsing "?" circle
        for w2,aa2 in [(sc(5),200),(sc(3),120)]:
            draw.ellipse((cx2-dr2,cy2-dr2,cx2+dr2,cy2+dr2),
                         outline=(255,200,30,aa2), width=w2)
        try:
            fq = ImageFont.truetype("/System/Library/Fonts/Supplemental/Impact.ttf", sc(28))
        except: fq = ImageFont.load_default()
        draw.text((cx2,cy2), "?", font=fq, fill=(255,210,40,230), anchor="mm")

# ── 5. VS divider ─────────────────────────────────────────────────────────────
vcx = PAD + PW + GAP//2
vcy = PTOP + PH//2
vr  = sc(28)
draw.ellipse((vcx-vr,vcy-vr,vcx+vr,vcy+vr), fill=col("#FF4757"))
draw.ellipse((vcx-vr+sc(3),vcy-vr+sc(3),vcx+vr-sc(3),vcy+vr-sc(3)),
             fill=col("#FF6B78"))
try:
    fvs = ImageFont.truetype("/System/Library/Fonts/Supplemental/Impact.ttf", sc(22))
except: fvs = ImageFont.load_default()
draw.text((vcx,vcy),"VS",font=fvs,fill=(255,255,255,255),anchor="mm")

# ── 6. Labels under panels ────────────────────────────────────────────────────
try:
    flbl = ImageFont.truetype("/System/Library/Fonts/Supplemental/Impact.ttf", sc(22))
except: flbl = ImageFont.load_default()
draw.text((P_LEFT  + PW//2, PTOP+PH+sc(10)), "IMAGE A",
          font=flbl, fill=col("#A0C0FF",200), anchor="mt")
draw.text((P_RIGHT + PW//2, PTOP+PH+sc(10)), "IMAGE B",
          font=flbl, fill=col("#A0C0FF",200), anchor="mt")

# ── 7. Main title ─────────────────────────────────────────────────────────────
TX = PAD + PW + PW + GAP + sc(230)   # right-side text column centre (~1050 at 1×)
try:
    ft_big  = ImageFont.truetype("/System/Library/Fonts/Supplemental/Impact.ttf", sc(76))
    ft_mid  = ImageFont.truetype("/System/Library/Fonts/Supplemental/Impact.ttf", sc(46))
    ft_sm   = ImageFont.truetype("/System/Library/Fonts/Supplemental/Impact.ttf", sc(28))
    ft_xs   = ImageFont.truetype("/System/Library/Fonts/Supplemental/Impact.ttf", sc(20))
except:
    ft_big = ft_mid = ft_sm = ft_xs = ImageFont.load_default()

# "SPOT THE" small
draw.text((TX+sc(4),PTOP+sc(4)), "SPOT THE", font=ft_mid,
          fill=(0,0,0,120), anchor="mt")
draw.text((TX,PTOP), "SPOT THE", font=ft_mid,
          fill=col("#FFFFFF",230), anchor="mt")

# "DIFFERENCE" large gold
dy_diff = PTOP + sc(66)
draw.text((TX+sc(5),dy_diff+sc(5)), "DIFFERENCE", font=ft_big,
          fill=(0,0,0,140), anchor="mt")
draw.text((TX,dy_diff), "DIFFERENCE", font=ft_big,
          fill=col("#FFD93D"), anchor="mt")
# white highlight pass
draw.text((TX,dy_diff), "DIFFERENCE", font=ft_big,
          fill=col("#FFFFFF",40), anchor="mt")

# underline rule
rul_y = dy_diff + sc(104)
draw.rectangle((TX-sc(165), rul_y, TX+sc(165), rul_y+sc(5)),
               fill=col("#F0B830",200))

# "CAN YOU FIND ALL" + count
draw.text((TX, rul_y+sc(14)), "CAN YOU FIND ALL", font=ft_sm,
          fill=col("#D0E8FF",210), anchor="mt")
draw.text((TX, rul_y+sc(52)), "60 DIFFERENCES?", font=ft_mid,
          fill=col("#FF4757",255), anchor="mt")

# ── 8. Badges ─────────────────────────────────────────────────────────────────
# EP 01 badge
ep_x = TX; ep_y = rul_y + sc(118)
draw.rounded_rectangle((ep_x-sc(80),ep_y,ep_x+sc(80),ep_y+sc(50)),
                        radius=sc(8), fill=col("#1A2E6E",240),
                        outline=col("#F0B830",200), width=sc(3))
draw.text((ep_x, ep_y+sc(6)), "EPISODE  01", font=ft_sm,
          fill=col("#F0B830",240), anchor="mt")

# Difficulty pills stacked vertically
lv_y = ep_y + sc(60)
for i,(hx2,label2,sub2) in enumerate([
    ("#2ED573","BEGINNER",   "5 LEVELS"),
    ("#FFA502","INTERMEDIATE","5 LEVELS"),
    ("#FF4757","EXPERT",      "5 LEVELS"),
]):
    py3 = lv_y + i*sc(42)
    draw.rounded_rectangle((ep_x-sc(120),py3,ep_x+sc(120),py3+sc(36)),
                            radius=sc(18), fill=col(hx2,28),
                            outline=col(hx2,200), width=sc(2))
    draw.ellipse((ep_x-sc(110),py3+sc(8),ep_x-sc(90),py3+sc(28)),
                 fill=col(hx2,200))
    draw.text((ep_x-sc(80),py3+sc(4)), label2, font=ft_xs,
              fill=col("#FFFFFF",230))
    draw.text((ep_x+sc(60),py3+sc(4)), sub2, font=ft_xs,
              fill=col(hx2,180))

# ── 9. Eagle eye watermark logo (top-right) ───────────────────────────────────
logo_cx = RW - sc(68); logo_cy = sc(52); logo_r = sc(42)
# iris
for r2,hx2 in [(logo_r,"#7B3F00"),(sc(36),"#C96E0A"),(sc(30),"#E89020"),(sc(22),"#F0A828")]:
    draw.ellipse((logo_cx-r2,logo_cy-r2,logo_cx+r2,logo_cy+r2),fill=col(hx2))
draw.ellipse((logo_cx-sc(14),logo_cy-sc(14),logo_cx+sc(14),logo_cy+sc(14)),fill=col("#0A0500"))
# tiny eagle
for pts,fc2 in [
    ([(logo_cx,logo_cy-sc(8)),(logo_cx+sc(7),logo_cy),(logo_cx,logo_cy+sc(5)),(logo_cx-sc(7),logo_cy)],(255,255,255,200)),
    ([(logo_cx-sc(7),logo_cy),(logo_cx-sc(16),logo_cy-sc(7)),(logo_cx-sc(14),logo_cy-sc(2))],(255,255,255,200)),
    ([(logo_cx+sc(7),logo_cy),(logo_cx+sc(16),logo_cy-sc(7)),(logo_cx+sc(14),logo_cy-sc(2))],(255,255,255,200)),
]:
    draw.polygon(pts,fill=fc2)
draw.ellipse((logo_cx-logo_r,logo_cy-logo_r,logo_cx+logo_r,logo_cy+logo_r),
             outline=col("#F0B830",180), width=sc(3))
draw.text((logo_cx, logo_cy+logo_r+sc(6)), "EagleEyePuzzles",
          font=ft_xs, fill=col("#A0B8D8",180), anchor="mt")

# ── 10. Accent strips top / bottom ───────────────────────────────────────────
strip_w = RW // 3
for i,hx2 in enumerate(["#2ED573","#FFA502","#FF4757"]):
    draw.rectangle((i*strip_w,0,(i+1)*strip_w,sc(10)), fill=col(hx2,220))
    draw.rectangle((i*strip_w,RH-sc(10),(i+1)*strip_w,RH), fill=col(hx2,220))

# ── 11. Downsample → 1280×720 ────────────────────────────────────────────────
out = img.resize((W,H), Image.LANCZOS)
out.save("/Users/shyam/Documents/spot_the_difference/eagleeyepuzzles_thumb_ep01.png")
print("saved eagleeyepuzzles_thumb_ep01.png")
