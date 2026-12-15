"""
EagleEyePuzzles — YouTube channel banner generator.
YouTube banner: 2560×1440 px
Safe zone (all devices): 1546×423 px centred at (1280, 720)
Output: eagleeyepuzzles_banner.png
"""
import math, random
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H = 2560, 1440

img  = Image.new("RGB", (W, H), (8, 12, 36))
draw = ImageDraw.Draw(img, "RGBA")

# ── helpers ──────────────────────────────────────────────────────────────────
def col(hex_str, a=255):
    h = hex_str.lstrip("#")
    return (int(h[0:2],16), int(h[2:4],16), int(h[4:6],16), a)

def lerp_col(c1, c2, t):
    return tuple(int(c1[i]+(c2[i]-c1[i])*t) for i in range(len(c1)))

def ease(t): return t*t*(3-2*t)

# ── 1. Background gradient (dark navy top → near-black bottom) ───────────────
for y in range(H):
    t  = y / H
    c  = lerp_col((12,18,52,255),(4,6,20,255), t)
    draw.line([(0,y),(W,y)], fill=c[:3])

# ── 2. Centre radial glow ────────────────────────────────────────────────────
glow_layer = Image.new("RGBA",(W,H),(0,0,0,0))
gd = ImageDraw.Draw(glow_layer)
steps = 60
for i in range(steps,0,-1):
    t  = i/steps
    rw = int(820*t); rh = int(260*t)
    aa = int(55*(1-t))
    gd.ellipse((1280-rw,720-rh,1280+rw,720+rh), fill=(30,60,160,aa))
glow_b = glow_layer.filter(ImageFilter.GaussianBlur(60))
img.paste(Image.alpha_composite(Image.new("RGBA",(W,H),(0,0,0,0)), glow_b).convert("RGB"),
          mask=glow_b.split()[3])

# ── 3. Star field ─────────────────────────────────────────────────────────────
prng = random.Random(7)
for _ in range(340):
    sx = prng.randint(0,W); sy = prng.randint(0,H)
    ss = prng.uniform(0.8,2.4); sa = prng.randint(60,180)
    draw.ellipse((sx-ss,sy-ss,sx+ss,sy+ss), fill=(255,255,255,sa))

# ── 4. Big eagle-eye graphic — left side ─────────────────────────────────────
EX, EY = 460, 720     # eye centre
ER      = 420          # outer radius

def iris_ring(cx,cy,r,c_hex,alpha=255):
    rc = col(c_hex, alpha)
    draw.ellipse((cx-r,cy-r,cx+r,cy+r), fill=rc)

# iris layers (outer → inner)
for r_i, hx in [
    (380,"#6B3200"),(355,"#8F4500"),(330,"#AE5800"),(305,"#C96E0A"),
    (280,"#D97E18"),(255,"#E89020"),(228,"#F0A828"),(200,"#DFCA38"),
    (172,"#C8820E"),(145,"#A05E06"),(120,"#703A00"),
]:
    iris_ring(EX, EY, r_i, hx)

# iris streaks
for _ in range(220):
    ang  = prng.uniform(0,2*math.pi)
    r0   = prng.randint(55,110); r1 = prng.randint(115,370)
    brt  = prng.uniform(0.0,0.22); lw = prng.randint(1,3)
    sc2  = (255,200,70,int(brt*160))
    draw.line([(int(EX+r0*math.cos(ang)),int(EY+r0*math.sin(ang))),
               (int(EX+r1*math.cos(ang)),int(EY+r1*math.sin(ang)))],
              fill=sc2, width=lw)

# pupil
draw.ellipse((EX-128,EY-128,EX+128,EY+128), fill=col("#2A1200"))
draw.ellipse((EX-108,EY-108,EX+108,EY+108), fill=col("#0A0500"))

# eagle in pupil
def eagle_silhouette(cx,cy,sc3=1.0,alpha=220):
    ea = (255,255,255,alpha)
    pts_body=[(cx+int(x*sc3),cy+int(y*sc3)) for x,y in [
        (0,-12),(15,-2),(17,12),(9,36),(0,40),(-9,36),(-17,12),(-15,-2)]]
    draw.polygon(pts_body, fill=ea)
    pts_lw=[(cx+int(x*sc3),cy+int(y*sc3)) for x,y in [
        (-17,12),(-100,-30),(-94,-10),(-44,20),(-22,30)]]
    draw.polygon(pts_lw, fill=ea)
    pts_rw=[(cx+int(x*sc3),cy+int(y*sc3)) for x,y in [
        (17,12),(100,-30),(94,-10),(44,20),(22,30)]]
    draw.polygon(pts_rw, fill=ea)
    pts_tail=[(cx+int(x*sc3),cy+int(y*sc3)) for x,y in [
        (-10,36),(10,36),(16,62),(0,57),(-16,62)]]
    draw.polygon(pts_tail, fill=ea)
    draw.ellipse((cx+int(-11*sc3),cy+int(-30*sc3),cx+int(11*sc3),cy+int(-8*sc3)),fill=ea)
    beak_pts=[(cx+int(x*sc3),cy+int(y*sc3)) for x,y in [(9,-22),(22,-17),(9,-13)]]
    draw.polygon(beak_pts, fill=(240,192,48,alpha))

eagle_silhouette(EX, EY+12, sc3=0.84)

# specular glint
for rr,aa in [(56,70),(36,110),(18,150),(8,90)]:
    gx=EX-74; gy=EY-74
    draw.ellipse((gx-rr,gy-rr,gx+rr,gy+rr), fill=(255,255,255,aa))

# limbal ring
for t,aa in [(385,180),(392,100),(398,40)]:
    draw.ellipse((EX-t,EY-t,EX+t,EY+t), outline=(10,5,0,aa), width=5)

# gold border
draw.ellipse((EX-ER,EY-ER,EX+ER,EY+ER), outline=col("#F0B830",220), width=10)

# fade eye into background on the left edge (soft vignette)
fade = Image.new("RGBA",(W,H),(0,0,0,0))
fd   = ImageDraw.Draw(fade)
for i in range(80):
    t  = 1-(i/80)**0.5
    aa = int(220*t)
    fd.rectangle((0,0,i*5,H), fill=(4,6,20,aa))
fade_b = fade.filter(ImageFilter.GaussianBlur(20))
img.paste(Image.alpha_composite(Image.new("RGBA",(W,H),(0,0,0,0)),fade_b).convert("RGB"),
          mask=fade_b.split()[3])

# ── 5. Right-side decorative puzzle panels ───────────────────────────────────
# Two small side-by-side "panels" hinting at the game
panel_x = 2050; panel_y = 580; pw = 180; ph = 180; gap = 18
for px_off, is_b in [(0, False),(pw+gap, True)]:
    px0 = panel_x+px_off; py0 = panel_y
    # panel bg
    draw.rounded_rectangle((px0,py0,px0+pw,py0+ph), radius=14,
                            fill=col("#0D1A44",230), outline=col("#F0B830",180), width=3)
    # simple "scene": sky strip
    draw.rectangle((px0+8,py0+8,px0+pw-8,py0+ph//2-4), fill=col("#1A6FAA",200))
    # sun
    sx=px0+30; sy=py0+28
    draw.ellipse((sx-16,sy-16,sx+16,sy+16), fill=col("#FFD93D",230))
    if not is_b:
        for ri in range(5):
            ang2=ri*72*math.pi/180
            draw.line([(int(sx+18*math.cos(ang2)),int(sy+18*math.sin(ang2))),
                       (int(sx+28*math.cos(ang2)),int(sy+28*math.sin(ang2)))],
                      fill=col("#FFD93D",200), width=3)
    # ground
    draw.rectangle((px0+8,py0+ph//2-4,px0+pw-8,py0+ph-8), fill=col("#3D8A3D",200))
    # tree
    tx=px0+120; ty=py0+ph//2-4
    draw.rectangle((tx-5,ty-30,tx+5,ty+5), fill=col("#5C3A1E",200))
    draw.ellipse((tx-24,ty-70,tx+24,ty-20), fill=col("#2ED573",210))
    if not is_b:
        draw.ellipse((tx-20,ty-80,tx+20,ty-38), fill=col("#22B85A",210))
    else:
        # B version: tree color changed
        draw.ellipse((tx-24,ty-70,tx+24,ty-20), fill=col("#FF6B35",210))
    # "DIFF" circle on B panel
    if is_b:
        draw.ellipse((px0+65,py0+65,px0+115,py0+115),
                     outline=col("#FF4757",255), width=4)
        draw.ellipse((px0+73,py0+73,px0+107,py0+107),
                     outline=col("#FF4757",180), width=2)

# label under panels
try:
    fn_xs = ImageFont.truetype("/System/Library/Fonts/Supplemental/Impact.ttf", 22)
except:
    fn_xs = ImageFont.load_default()
draw.text((panel_x + pw + gap//2, panel_y+ph+10), "SPOT THE DIFFERENCE",
          font=fn_xs, fill=col("#F0B830",200), anchor="mt")

# ── 6. Difficulty tier pills (right column) ───────────────────────────────────
pill_data = [
    ("BEGINNER",     "#2ED573", "3 DIFFERENCES"),
    ("INTERMEDIATE", "#FFA502", "4 DIFFERENCES"),
    ("EXPERT",       "#FF4757", "5 DIFFERENCES"),
]
try:
    fn_pill = ImageFont.truetype("/System/Library/Fonts/Supplemental/Impact.ttf", 26)
    fn_sub  = ImageFont.truetype("/System/Library/Fonts/Supplemental/Impact.ttf", 19)
except:
    fn_pill = ImageFont.load_default(); fn_sub = fn_pill

py_start = 820
for i,(label,hx,sub) in enumerate(pill_data):
    py2 = py_start + i*72
    draw.rounded_rectangle((2000,py2,2360,py2+56), radius=28,
                            fill=col(hx,30), outline=col(hx,200), width=2)
    draw.ellipse((2012,py2+12,2040,py2+40), fill=col(hx,220))
    draw.text((2056,py2+10), label, font=fn_pill, fill=col("#FFFFFF",230))
    draw.text((2056,py2+34), sub,   font=fn_sub,  fill=col(hx,200))

# ── 7. Channel name — centre safe-zone ───────────────────────────────────────
# Safe zone: x 507–2053, y 508–931  (centred at 1280, 720)
CX2 = 1280

try:
    fn_title  = ImageFont.truetype("/System/Library/Fonts/Supplemental/Impact.ttf", 148)
    fn_sub2   = ImageFont.truetype("/System/Library/Fonts/Supplemental/Impact.ttf", 72)
    fn_tag    = ImageFont.truetype("/System/Library/Fonts/Supplemental/Impact.ttf", 36)
except:
    fn_title = ImageFont.load_default()
    fn_sub2  = fn_title; fn_tag = fn_title

# Shadow passes
for dx,dy in [(5,5),(3,3)]:
    draw.text((CX2+dx, 638+dy), "EAGLE EYE",
              font=fn_title, fill=(0,0,0,120), anchor="mt")
    draw.text((CX2+dx, 796+dy), "PUZZLES",
              font=fn_sub2,  fill=(0,0,0,120), anchor="mt")

# Gold gradient on title: draw twice, slightly offset
draw.text((CX2, 638), "EAGLE EYE",
          font=fn_title, fill=col("#FFD93D"), anchor="mt")
# Lighter highlight pass
draw.text((CX2, 638), "EAGLE EYE",
          font=fn_title, fill=col("#FFFFFF",55), anchor="mt")

draw.text((CX2, 796), "PUZZLES",
          font=fn_sub2, fill=col("#FFFFFF",230), anchor="mt")

# Tagline
draw.text((CX2, 884), "SPOT THE DIFFERENCE  •  NEW PUZZLE VIDEO EVERY WEEK",
          font=fn_tag, fill=col("#A0B8D8",210), anchor="mt")

# Decorative rule lines either side of "EAGLE EYE"
for x0,x1 in [(730,970),(1590,1830)]:
    draw.rectangle((x0,712,x1,718), fill=col("#F0B830",160))
    draw.rectangle((x0+6,718,x1-6,720), fill=col("#F0B830",60))

# ── 8. Accent strip top + bottom ─────────────────────────────────────────────
strip_colors = ["#2ED573","#FFA502","#FF4757"]
sw = W // 3
for i,hx in enumerate(strip_colors):
    draw.rectangle((i*sw,0,(i+1)*sw,8), fill=col(hx,220))
    draw.rectangle((i*sw,H-8,(i+1)*sw,H), fill=col(hx,220))

# Thin gold line just inside top/bottom strips
draw.rectangle((0,8,W,14), fill=col("#F0B830",80))
draw.rectangle((0,H-14,W,H-8), fill=col("#F0B830",80))

# ── 9. Magnifying glass icon (above tagline) ──────────────────────────────────
mx, my = CX2, 598   # slightly above title
mg_r = 24
draw.ellipse((mx-mg_r,my-mg_r,mx+mg_r,my+mg_r), outline=col("#F0B830",200), width=5)
draw.line([(mx+int(mg_r*0.72),my+int(mg_r*0.72)),(mx+mg_r+22,my+mg_r+22)],
          fill=col("#F0B830",200), width=6)
draw.line([(mx+int(mg_r*0.72)+3,my+int(mg_r*0.72)+3),(mx+mg_r+19,my+mg_r+19)],
          fill=col("#FFD93D",100), width=3)

# ── 10. Puzzle-piece silhouettes scattered (subtle, low opacity) ───────────────
def puzzle_piece(draw2, x, y, size=70, angle=0, alpha=25):
    tmp = Image.new("RGBA",(size*4,size*4),(0,0,0,0))
    td  = ImageDraw.Draw(tmp)
    s   = size; cx3=size*2; cy3=size*2; nt=s//4
    body=[(cx3,cy3-s//2),(cx3+s//2,cy3-s//2),(cx3+s//2,cy3),(cx3,cy3+s//2),
          (cx3-s//2,cy3+s//2),(cx3-s//2,cy3)]
    td.polygon(body, fill=(255,215,50,alpha))
    td.ellipse((cx3,cy3-s//2-nt,cx3+nt*2,cy3-s//2+nt), fill=(255,215,50,alpha))
    td.ellipse((cx3+s//2-nt,cy3-nt,cx3+s//2+nt,cy3+nt), fill=(0,0,0,0))
    rot = tmp.rotate(-angle, resample=Image.BICUBIC)
    img.paste(rot.convert("RGB"), (x-size*2, y-size*2), mask=rot.split()[3])

prng2 = random.Random(13)
for _ in range(18):
    px2 = prng2.randint(50,W-50); py2 = prng2.randint(20,H-20)
    # keep away from centre text zone
    if 900 < px2 < 1660 and 580 < py2 < 950: continue
    ps  = prng2.randint(40,90); pa2 = prng2.randint(10,30)
    ang3= prng2.randint(0,359)
    puzzle_piece(draw, px2, py2, ps, ang3, pa2)

# ── 11. Final save ────────────────────────────────────────────────────────────
img.save("/Users/shyam/Documents/spot_the_difference/eagleeyepuzzles_banner.png", optimize=True)
print("saved eagleeyepuzzles_banner.png")
