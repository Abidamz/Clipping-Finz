"""
FACELESS GUY brand assets - deterministic vector-style render.
Pure black background, pure white artwork. No colour, no gradients, no text in the DP.

Outputs:
  brand/faceless-guy-dp.png       1080x1080 profile picture
  brand/faceless-guy-banner.png   1500x500  YouTube/profile banner
"""
import math, os
from PIL import Image, ImageDraw, ImageFont

OUT = "/home/user/Clipping-Finz/brand"
os.makedirs(OUT, exist_ok=True)

FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

BLACK = (0, 0, 0)
WHITE = (255, 255, 255)


def hooded_figure(d, cx, cy, scale, fg, bg):
    """Peaked cowl, fully void face. Slightly asymmetric-friendly, clean hem."""
    S = scale

    def P(pts):
        return [(cx + x * S, cy + y * S) for x, y in pts]

    # ---- cowl (peak + symmetric hem) ---------------------------------------
    pts = [(0, -310)]
    for a in range(0, 91, 5):                       # right shoulder of the cowl
        t = math.radians(a)
        x = 330 * math.sin(t) ** 0.92
        y = -310 + 640 * (1 - math.cos(t)) / 1.0 * 0.98
        pts.append((x, min(y, 330)))
    pts.append((330, 330))
    for a in range(90, -1, -5):                     # mirror back up the left
        t = math.radians(a)
        x = -330 * math.sin(t) ** 0.92
        y = -310 + 640 * (1 - math.cos(t)) * 0.98
        pts.append((x, min(y, 330)))
    d.polygon(P(pts), fill=fg)

    # ---- shoulders (drawn over the hem so the join is clean) ---------------
    sh = P([(-620, 780), (-560, 560), (-430, 400), (-280, 316),
            (280, 316), (430, 400), (560, 560), (620, 780)])
    d.polygon(sh, fill=fg)

    # ---- face void ---------------------------------------------------------
    face = []
    for i in range(73):
        t = 2 * math.pi * i / 72.0
        face.append((134 * math.cos(t), -18 + 168 * math.sin(t)))
    d.polygon(P(face), fill=bg)


# =========================== DP ============================================
N = 1080
dp = Image.new("RGB", (N, N), BLACK)
d = ImageDraw.Draw(dp)
hooded_figure(d, N / 2, 400, 0.62, WHITE, BLACK)
dp.save(os.path.join(OUT, "faceless-guy-dp.png"))

# small-size readability proof sheet
proof = Image.new("RGB", (720, 240), (24, 24, 24))
for i, s in enumerate([32, 64, 96, 160]):
    thumb = dp.resize((s, s), Image.LANCZOS)
    proof.paste(thumb, (40 + sum([32, 64, 96, 160][:i]) + 30 * i, 120 - s // 2))
proof.save("/tmp/dp-proof.png")

# =========================== BANNER ========================================
W, H = 1500, 500
ban = Image.new("RGB", (W, H), BLACK)
bd = ImageDraw.Draw(ban)
hooded_figure(bd, 250, 210, 0.30, WHITE, BLACK)

f1 = ImageFont.truetype(FB, 96)
f2 = ImageFont.truetype(FR, 38)
bd.text((470, 150), "FACELESS GUY", font=f1, fill=WHITE)
bd.line([(472, 268), (1020, 268)], fill=WHITE, width=3)
bd.text((472, 290), "Free AI tools  ·  Real websites  ·  No coding", font=f2, fill=(200, 200, 200))
ban.save(os.path.join(OUT, "faceless-guy-banner.png"))

print("done")
