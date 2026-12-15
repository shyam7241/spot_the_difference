"""
EagleEyePuzzles — Video watermark (150×150 px PNG with transparency).
YouTube spec: 150×150 px, PNG, under 1MB
"""
import math, random, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W = H = 300   # 2× render, downsample to 150
CX = CY = 150
R  = 136

def col(h): h=h.lstrip("#"); return (int(h[0:2],16),int(h[2:4],16),int(h[4:6],16))

# Render on solid dark base
rgb = Image.new("RGB", (W,H), (5,8,28))
draw = ImageDraw.Draw(rgb)

# ── iris layers (outer → inner) ───────────────────────────────────────────────
for r_i, hx in [
    (108,"#6B3200"),(100,"#9A4A00"),(91,"#C06A0A"),
    (81, "#D97E18"),(70, "#E89020"),(60, "#F0A828"),
    (49, "#E09018"),(39, "#B86808"),(30, "#803A00"),
]:
    draw.ellipse((CX-r_i,CY-r_i,CX+r_i,CY+r_i), fill=col(hx))

# iris streaks (texture)
prng = random.Random(42)
for _ in range(80):
    a  = prng.uniform(0, 2*math.pi)
    r0 = prng.randint(14,26); r1 = prng.randint(32,103)
    aa = prng.randint(25,70)
    draw.line([(int(CX+r0*math.cos(a)),int(CY+r0*math.sin(a))),
               (int(CX+r1*math.cos(a)),int(CY+r1*math.sin(a)))],
              fill=(min(255,224+aa),min(255,180+aa//2),60), width=1)

# ── pupil ─────────────────────────────────────────────────────────────────────
draw.ellipse((CX-31,CY-31,CX+31,CY+31), fill=col("#1A0A00"))
draw.ellipse((CX-24,CY-24,CX+24,CY+24), fill=(6,2,0))

# ── eagle silhouette — coordinates in pixels relative to (CX,CY) ─────────────
# Body fits inside pupil (~±11px wide, -14..+22 tall)
# Wings spread across iris (~±82px)
def pt(x, y, dy=4): return (CX+x, CY+y+dy)

WHITE = (242, 242, 242)
GOLD  = (240, 185, 40)

# Body
draw.polygon([pt(*p) for p in [(0,-14),(10,-2),(11,8),(6,20),(0,22),(-6,20),(-11,8),(-10,-2)]],
             fill=WHITE)
# Left wing
draw.polygon([pt(*p) for p in [(-11,6),(-82,-22),(-76,-5),(-36,12),(-14,18)]],
             fill=WHITE)
# Right wing
draw.polygon([pt(*p) for p in [(11,6),(82,-22),(76,-5),(36,12),(14,18)]],
             fill=WHITE)
# Tail
draw.polygon([pt(*p) for p in [(-6,20),(6,20),(10,38),(0,34),(-10,38)]],
             fill=(225,225,225))
# Head (small circle)
draw.ellipse((pt(-8,-26)[0], pt(-8,-26)[1], pt(8,-8)[0], pt(8,-8)[1]),
             fill=WHITE)
# Beak
draw.polygon([pt(*p) for p in [(8,-18),(18,-14),(8,-10)]], fill=GOLD)

# ── specular glint on iris ────────────────────────────────────────────────────
for rr, aa in [(14,55),(9,90),(5,130),(2,80)]:
    gx=CX-42; gy=CY-44
    draw.ellipse((gx-rr,gy-rr,gx+rr,gy+rr), fill=(255,255,min(255,180+aa)))

# ── gold border ring ──────────────────────────────────────────────────────────
draw.ellipse((CX-R,CY-R,CX+R,CY+R), outline=col("#F0B830"), width=8)
draw.ellipse((CX-R+5,CY-R+5,CX+R-5,CY+R-5), outline=col("#FFE87A"), width=2)

# ── "EagleEye" text ───────────────────────────────────────────────────────────
try:    ft = ImageFont.truetype("/System/Library/Fonts/Supplemental/Impact.ttf", 21)
except: ft = ImageFont.load_default()
draw.text((CX+1,CY+R-28),"EagleEye",font=ft,fill=(0,0,0),anchor="mt")
draw.text((CX,  CY+R-28),"EagleEye",font=ft,fill=col("#F0B830"),anchor="mt")

# ── clip to circle, convert to RGBA ───────────────────────────────────────────
out_rgba = rgb.convert("RGBA")
mask = Image.new("L",(W,H),0)
ImageDraw.Draw(mask).ellipse((CX-R,CY-R,CX+R,CY+R),fill=255)
final = Image.new("RGBA",(W,H),(0,0,0,0))
final.paste(out_rgba, mask=mask)

# Soft outer glow
glow = Image.new("RGBA",(W,H),(0,0,0,0))
gd   = ImageDraw.Draw(glow)
for expand,aa in [(22,10),(14,20),(7,38)]:
    gd.ellipse((CX-R-expand,CY-R-expand,CX+R+expand,CY+R+expand),
               outline=(240,180,20,aa), width=expand)
glow_b = glow.filter(ImageFilter.GaussianBlur(8))
final  = Image.alpha_composite(final, glow_b)

# ── downsample 300 → 150 ──────────────────────────────────────────────────────
out  = final.resize((150,150), Image.LANCZOS)
path = "/Users/shyam/Documents/spot_the_difference/eagleeyepuzzles_watermark.png"
out.save(path)
print(f"saved — {os.path.getsize(path)/1024:.1f} KB")

# Preview on dark background
prev = Image.new("RGB",(400,400),(10,15,40))
prev.paste(out.convert("RGB"), (125,125), mask=out.split()[3])
prev.save("/Users/shyam/Documents/spot_the_difference/eagleeyepuzzles_watermark_preview.png")
print("preview saved")
