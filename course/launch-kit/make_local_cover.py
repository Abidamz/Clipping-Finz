"""
Cover image for the Selar product page:
"Find Local Businesses With No Website - Build Them One With Free AI"

Same visual language as the other launch assets (dark, orange accent,
DejaVu Sans). No dates, no income claims.

Output: local-website-cover-1080.png (1080 x 1080)
Run:    python3 course/launch-kit/make_local_cover.py
"""
import os
import pymupdf
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor

FDIR = "/usr/share/fonts/truetype/dejavu"
pdfmetrics.registerFont(TTFont("DJ", os.path.join(FDIR, "DejaVuSans.ttf")))
pdfmetrics.registerFont(TTFont("DJB", os.path.join(FDIR, "DejaVuSans-Bold.ttf")))

BG     = HexColor("#0b0d12")
BG2    = HexColor("#12161f")
BG3    = HexColor("#0f141c")
WHITE  = HexColor("#ffffff")
ORANGE = HexColor("#f0872a")
TEAL   = HexColor("#3ddc97")
DIM    = HexColor("#5d6779")
LIGHT  = HexColor("#aab4c6")
RULE   = HexColor("#232a38")

HERE = os.path.dirname(os.path.abspath(__file__))


def brand(c, x, y, text, color, size, space=2.6):
    c.saveState()
    c.setFillColor(color)
    c.setFont("DJB", size)
    t = c.beginText()
    t.setTextOrigin(x, y)
    t.setCharSpace(space)
    t.textOut(text.upper())
    c.drawText(t)
    c.restoreState()


def wrap(c, text, font, size, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if c.stringWidth(t, font, size) <= maxw:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def fit(c, text, font, start, maxw):
    """Largest size <= start whose width fits maxw."""
    s = start
    while s > 20 and c.stringWidth(text, font, s) > maxw:
        s -= 1
    return s


def cover(path, W=1080, H=1080):
    c = canvas.Canvas(path, pagesize=(W, H))

    # background
    c.setFillColor(BG)
    c.rect(0, 0, W, H, stroke=0, fill=1)
    c.setFillColor(BG2)
    c.circle(W * 0.96, H * 0.90, 250, stroke=0, fill=1)
    c.setFillColor(BG3)
    c.circle(W * 0.02, H * 0.08, 190, stroke=0, fill=1)

    M = 82
    RIGHT = W - M
    MAXW = RIGHT - M

    # ---- header
    brand(c, M, H - 96, "The Faceless Guy", TEAL, 17)
    brand(c, RIGHT - c.stringWidth("PLAYBOOK", "DJB", 16) - 16 * 2.6, H - 96,
          "Playbook", DIM, 16)

    # ---- title stack
    l1 = "BUILD WEBSITES"
    l2 = "FOR LOCAL"
    l3 = "BUSINESSES"

    s1 = fit(c, l1, "DJB", 104, MAXW)
    s3 = fit(c, l3, "DJB", 104, MAXW)
    size = min(s1, s3)

    c.setFillColor(WHITE)
    c.setFont("DJB", size)
    c.drawString(M, H - 262, l1)

    c.setFont("DJB", size)
    c.drawString(M, H - 262 - size * 1.06, l2)

    c.setFillColor(ORANGE)
    c.setFont("DJB", size)
    c.drawString(M, H - 262 - size * 2.12, l3)

    y_after_title = H - 262 - size * 2.12

    # ---- rule
    c.setStrokeColor(ORANGE)
    c.setLineWidth(6)
    c.line(M, y_after_title - 46, M + 170, y_after_title - 46)

    # ---- subhead
    c.setFillColor(LIGHT)
    c.setFont("DJ", 29)
    sub = "Find them on Google Maps. Build the site with free AI tools. Get paid."
    y = y_after_title - 100
    for ln in wrap(c, sub, "DJ", 29, MAXW - 20):
        c.drawString(M, y, ln)
        y -= 40

    # ---- three parts
    parts = [
        ("01", "Find local businesses with no website"),
        ("02", "Build a clean site with free AI"),
        ("03", "Approach the owner and get paid"),
    ]
    y -= 22
    for num, label in parts:
        c.setFillColor(ORANGE)
        c.setFont("DJB", 20)
        c.drawString(M, y, num)
        c.setFillColor(HexColor("#c8d0de"))
        c.setFont("DJ", 24)
        c.drawString(M + 62, y, label)
        y -= 46

    # ---- footer
    c.setStrokeColor(RULE)
    c.setLineWidth(1.4)
    c.line(M, 178, RIGHT, 178)

    c.setFillColor(HexColor("#c8d0de"))
    c.setFont("DJB", 21)
    c.drawString(M, 138, "PDF playbook")

    c.setFillColor(DIM)
    c.setFont("DJ", 19)
    c.drawString(M, 106, "No coding  \u00b7  phone-only is fine  \u00b7  no income promised")

    c.setFillColor(DIM)
    c.setFont("DJ", 18)
    c.drawRightString(RIGHT, 106, "Nigeria & Kenya")

    c.showPage()
    c.save()


if __name__ == "__main__":
    pdf = os.path.join(HERE, "_local_cover.pdf")
    cover(pdf)
    d = pymupdf.open(pdf)
    pix = d[0].get_pixmap(dpi=72)  # authored at final pixel size
    out = os.path.join(HERE, "local-website-cover-1080.png")
    pix.save(out)
    d.close()
    os.remove(pdf)
    print("wrote", out, pix.width, "x", pix.height)
