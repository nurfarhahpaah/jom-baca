"""BacaBloom - JOM LEKAT STICKER DOT!  (Buku 1-6, 36 halaman A4 potret)
Jalankan:  python3 jana_sticker_dot.py
Hasil:  jom-lekat-sticker-dot-buku1-6.pdf  dan  png/halaman-XX-<huruf>.png (2480 x 3508 px, 300 DPI)
"""
import os, math, subprocess
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from fontTools.ttLib import TTFont as FT
from fontTools.pens.boundsPen import BoundsPen
import huruf_dot as H

HERE = os.path.dirname(os.path.abspath(__file__))
FM, FB = os.path.join(HERE, "Outfit-Medium.ttf"), os.path.join(HERE, "Outfit-Bold.ttf")
pdfmetrics.registerFont(TTFont("Outfit", FM)); pdfmetrics.registerFont(TTFont("Outfit-Bold", FB))
_ft = FT(FM); _gs = _ft.getGlyphSet(); _cmap = _ft.getBestCmap(); UPM = _ft["head"].unitsPerEm

PW, PH = A4
MARGIN = 10 * mm
INK = (0.12, 0.16, 0.22); GREY = (0.32, 0.35, 0.40)

# ---- isi: (halaman, buku, huruf) ----
BUKU = {1: "nb", 2: "msk", 3: "tycp", 4: "dglr", 5: "hjwfz",
        6: "nbmskt" + "ycpdglrhjwfz"}
HALAMAN = [(b, ch) for b in range(1, 7) for ch in BUKU[b]]
assert len(HALAMAN) == 36

def top(yy):            # y dari atas halaman (mm) -> koordinat PDF
    return PH - yy * mm

def glyph_bbox(ch):
    bp = BoundsPen(_gs); _gs[_cmap[ord(ch)]].draw(bp); return bp.bounds   # unit font

# ---- Ultraman Ginga chibi, pose menghadap depan, kedua-dua tangan memegang bingkai ----
PERAK = (0.90, 0.91, 0.94); MERAH = (0.88, 0.20, 0.25); SIAN = (0.15, 0.72, 0.85)
LINE = (0.15, 0.15, 0.20); KUNING = (1.0, 0.90, 0.25)

def ultraman(c, x, y, size, ch):
    """Kotak lukisan 100 x 112 unit; (x,y) = penjuru kiri bawah; size = lebar (pt)."""
    c.saveState(); c.translate(x, y); c.scale(size / 100.0, size / 100.0)
    c.setLineWidth(1.3); c.setStrokeColorRGB(*LINE); c.setLineJoin(1); c.setLineCap(1)
    def rr(x0, y0, w, h, r, fill):
        c.setFillColorRGB(*fill); c.roundRect(x0, y0, w, h, r, stroke=1, fill=1)
    def circ(cx, cy, r, fill):
        c.setFillColorRGB(*fill); c.circle(cx, cy, r, stroke=1, fill=1)
    def poly(pts, fill):
        p = c.beginPath(); p.moveTo(*pts[0])
        for q in pts[1:]: p.lineTo(*q)
        p.close(); c.setFillColorRGB(*fill); c.drawPath(p, stroke=1, fill=1)
    # kaki
    rr(36, 2, 12, 17, 4, PERAK); rr(52, 2, 12, 17, 4, PERAK)
    rr(34, 0, 15, 7, 3.5, MERAH); rr(51, 0, 15, 7, 3.5, MERAH)
    # badan (perisai merah + perak + pemasa warna sian)
    rr(30, 38, 40, 30, 8, PERAK)
    rr(30, 40, 11, 26, 5, MERAH); rr(59, 40, 11, 26, 5, MERAH)
    # lengan sian menuju tepi bingkai
    for sx in (1, -1):
        px = 50 - sx * 20
        c.setLineWidth(9); c.setStrokeColorRGB(*LINE); c.setLineCap(1)
        c.line(px, 62, 50 - sx * 33, 48)
        c.setLineWidth(6.6); c.setStrokeColorRGB(*SIAN)
        c.line(px, 62, 50 - sx * 33, 48)
    c.setStrokeColorRGB(*LINE); c.setLineWidth(1.3)
    # bingkai putih berisi huruf rujukan
    c.setFillColorRGB(1, 1, 1); c.setStrokeColorRGB(*LINE); c.setLineWidth(2.2)
    c.roundRect(20, 6, 60, 46, 4, stroke=1, fill=1)
    c.setStrokeColorRGB(*SIAN); c.setLineWidth(1.2); c.roundRect(23.5, 9.5, 53, 39, 2, stroke=1, fill=0)
    # tangan (penumbuk perak) memegang tepi bingkai
    c.setLineWidth(1.3); c.setStrokeColorRGB(*LINE)
    circ(18, 48, 6, PERAK); circ(82, 48, 6, PERAK)
    # huruf rujukan di dalam bingkai
    xmin, ymin, xmax, ymax = glyph_bbox(ch)
    fs = 66.0                                  # unit lukisan (1 unit font = fs/UPM)
    k = fs / UPM
    gw, gh = (xmax - xmin) * k, (ymax - ymin) * k
    scale = min(1.0, 36.0 / gh, 40.0 / gw)
    fs *= scale; k *= scale
    c.setFillColorRGB(*INK); c.setFont("Outfit", fs)
    c.drawString(50 - (xmin + xmax) / 2 * k, 29 - (ymin + ymax) / 2 * k, ch)
    # kepala besar
    c.setStrokeColorRGB(*LINE); c.setLineWidth(1.3)
    rr(45, 103, 10, 9, 4, MERAH)                                # jambul
    circ(50, 84, 25, PERAK)
    poly([(30, 85), (44, 78), (45.5, 84), (33, 91)], KUNING)    # mata kuning
    poly([(70, 85), (56, 78), (54.5, 84), (67, 91)], KUNING)
    circ(31.5, 73.5, 3.6, (1, 0.8, 0.82)); circ(68.5, 73.5, 3.6, (1, 0.8, 0.82))
    c.setLineWidth(1.3); c.arc(44, 66, 56, 74, 200, 140)        # senyum
    circ(50, 56, 4.2, SIAN); circ(50, 56, 1.6, KUNING)          # pemasa warna
    c.restoreState()

# ---- halaman ----
def logo(c, x, yy, size):
    c.setFont("Outfit-Bold", size)
    wa = pdfmetrics.stringWidth("Baca", "Outfit-Bold", size)
    c.setFillColorRGB(*INK); c.drawString(x, top(yy), "Baca")
    c.setFillColorRGB(0.90, 0.35, 0.50); c.drawString(x + wa, top(yy), "Bloom")
    return wa + pdfmetrics.stringWidth("Bloom", "Outfit-Bold", size)

def halaman(c, no, buku, ch):
    cost, dots, _ = H.huruf(ch)
    c.setFillColorRGB(1, 1, 1); c.rect(0, 0, PW, PH, stroke=0, fill=1)
    # --- atas ---
    wl = logo(c, MARGIN, 18, 19)
    px, pw = MARGIN + wl + 6 * mm, 25 * mm                      # label BUKU
    c.setStrokeColorRGB(*INK); c.setLineWidth(0.8); c.setFillColorRGB(1, 1, 1)
    c.roundRect(px, top(21.2), pw, 8 * mm, 4 * mm, stroke=1, fill=0)
    c.setFillColorRGB(*INK); c.setFont("Outfit-Bold", 11.5)
    c.drawCentredString(px + pw / 2, top(18.4), f"BUKU {buku}")
    c.setFont("Outfit-Bold", 25); c.setFillColorRGB(*INK)
    c.drawString(MARGIN, top(36), "JOM LEKAT STICKER DOT!")
    c.setFont("Outfit", 11.5); c.setFillColorRGB(*GREY)
    c.drawString(MARGIN, top(45), "Bunyikan huruf. Lekatkan pelekat bulat")
    c.drawString(MARGIN, top(51), "pada ruangan yang disediakan.")
    # contoh pelekat merah
    r = H.D / 2 * mm
    c.setFillColorRGB(0.89, 0.15, 0.2); c.circle(MARGIN + r, top(64), r, stroke=0, fill=1)
    c.setFillColorRGB(*GREY); c.setFont("Outfit", 11)
    c.drawString(MARGIN + 2 * r + 4 * mm, top(64) - 1.4 * mm, "Contoh pelekat bulat")
    ultraman(c, PW - MARGIN - 52 * mm, top(70), 52 * mm, ch)
    # --- tengah: huruf besar daripada bulatan kosong ---
    xs = [p[0] for p in dots]; ys = [p[1] for p in dots]
    cx_mid, cy_mid = (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2
    zone_top, zone_bot = 76.0, 256.0                            # mm dari atas halaman
    ox = PW / 2 / mm - cx_mid
    oy = (zone_top + zone_bot) / 2 + cy_mid
    c.setStrokeColorRGB(0, 0, 0); c.setFillColorRGB(1, 1, 1); c.setLineWidth(0.5)
    for dx, dy in dots:
        x, yy = ox + dx, oy - dy
        assert MARGIN / mm + r / mm <= x <= (PW - MARGIN) / mm - r / mm
        assert zone_top - 1 <= yy - r / mm and yy + r / mm <= zone_bot + 1, (ch, yy)
        c.circle(x * mm, top(yy), r, stroke=1, fill=1)
    # --- bawah ---
    c.setFont("Outfit", 12); c.setFillColorRGB(*INK); c.setStrokeColorRGB(*INK); c.setLineWidth(0.6)
    for lx, lab, ex in ((MARGIN, "Nama:", 118 * mm), (128 * mm, "Tarikh:", PW - MARGIN)):
        c.drawString(lx, top(268), lab)
        w = pdfmetrics.stringWidth(lab, "Outfit", 12)
        c.line(lx + w + 2 * mm, top(268), ex, top(268))
    logo(c, MARGIN, 284, 12)
    c.setFont("Outfit", 9); c.setFillColorRGB(*GREY)
    c.drawString(MARGIN + 31 * mm, top(284), "Little Steps, Big Discoveries.")
    c.setFont("Outfit-Bold", 10); c.setFillColorRGB(*INK)
    c.drawRightString(PW - MARGIN, top(284), f"Halaman {no:02d}")

if __name__ == "__main__":
    pdf = os.path.join(HERE, "jom-lekat-sticker-dot-buku1-6.pdf")
    c = canvas.Canvas(pdf, pagesize=A4)
    c.setTitle("JOM LEKAT STICKER DOT! - BacaBloom (Buku 1-6)"); c.setAuthor("BacaBloom")
    for i, (b, ch) in enumerate(HALAMAN, 1):
        halaman(c, i, b, ch); c.showPage()
    c.save()
    os.makedirs(os.path.join(HERE, "png"), exist_ok=True)
    subprocess.run(["pdftoppm", "-r", "300", "-scale-to-x", "2480", "-scale-to-y", "3508", "-png",
                    pdf, os.path.join(HERE, "png", "halaman")], check=True)
    for f in os.listdir(os.path.join(HERE, "png")):
        no = int(f.split("-")[1].split(".")[0]); ch = HALAMAN[no - 1][1]
        os.replace(os.path.join(HERE, "png", f), os.path.join(HERE, "png", f"halaman-{no:02d}-{ch}-buku{HALAMAN[no-1][0]}.png"))
    print("siap:", pdf)
