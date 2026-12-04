"""BacaBloom - Jom Lekat Sticker Dot!  (A4 potret, vektor = tajam pada 300 DPI)
Jalankan:  python3 jana_sticker_dot.py [huruf ...]   (lalai: n)
Hasil: sticker-dot-<huruf>.pdf dan .png (300 DPI)
"""
import os, sys, math, subprocess
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

HERE = os.path.dirname(os.path.abspath(__file__))
pdfmetrics.registerFont(TTFont("Outfit", os.path.join(HERE, "Outfit-Medium.ttf")))
pdfmetrics.registerFont(TTFont("Outfit-Bold", os.path.join(HERE, "Outfit-Bold.ttf")))

W_PG, H_PG = A4
D = 15.0                 # diameter bulatan (mm) = pelekat 15 mm
GAP_MIN = 1.5            # jarak minimum antara tepi bulatan (mm)
SP = 19.0                # jarak pusat ke pusat yang disasarkan (mm)

# ---------- geometri huruf (mm, asal = penjuru kiri atas, y ke bawah) ----------
def catmull(pts, n=60):
    P = [pts[0]] + pts + [pts[-1]]
    out = []
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = P[i - 1], P[i], P[i + 1], P[i + 2]
        for k in range(n):
            t = k / n
            out.append(tuple(0.5 * ((2 * p1[j]) + (-p0[j] + p2[j]) * t +
                (2 * p0[j] - 5 * p1[j] + 4 * p2[j] - p3[j]) * t * t +
                (-p0[j] + 3 * p1[j] - 3 * p2[j] + p3[j]) * t ** 3) for j in (0, 1)))
    out.append(pts[-1])
    return out

def resample(poly, sp=SP, exact_end=True):
    """Titik sama jarak sepanjang polilin (termasuk hujung)."""
    d = [0]
    for a, b in zip(poly, poly[1:]):
        d.append(d[-1] + math.dist(a, b))
    L = d[-1]
    n = max(1, round(L / sp))
    pts = []
    for k in range(n + 1):
        s = L * k / n
        i = max(j for j in range(len(d)) if d[j] <= s + 1e-9)
        if i >= len(poly) - 1:
            pts.append(poly[-1]); continue
        f = (s - d[i]) / (d[i + 1] - d[i])
        pts.append((poly[i][0] + f * (poly[i + 1][0] - poly[i][0]),
                    poly[i][1] + f * (poly[i + 1][1] - poly[i][1])))
    return pts

def huruf_n():
    W, H = 100.0, 133.0
    batang = resample([(0, 0), (0, H)])                       # batang kiri
    lengkung = catmull([(0, 38), (18, 30), (36, 11), (54, 1), (73, 5),
                        (90, 20), (100, 42)])
    kanan = resample(lengkung + [(100, 43), (100, H)])        # lengkung + batang kanan
    return batang + kanan[1:], W, H                          # kongsi titik simpang kiri

HURUF = {"n": huruf_n}

def semak(pts):
    m = min(math.dist(a, b) for i, a in enumerate(pts) for b in pts[i + 1:])
    assert m >= D + GAP_MIN, f"bulatan terlalu rapat: {m:.1f} mm"
    return m

# ---------- Ultraman Ginga chibi (lukisan vektor ringkas, warna sama setiap halaman) ----------
PERAK = (0.90, 0.91, 0.93); MERAH = (0.88, 0.20, 0.25); BIRU = (0.25, 0.47, 0.80)
LINE = (0.15, 0.15, 0.2)

def ultraman(c, x, y, size):
    c.saveState(); c.translate(x, y); c.scale(size / 100.0, size / 100.0)
    c.setLineWidth(1.3); c.setStrokeColorRGB(*LINE); c.setLineJoin(1)
    def rr(x0, y0, w, h, r, fill):
        c.setFillColorRGB(*fill); c.roundRect(x0, y0, w, h, r, stroke=1, fill=1)
    def circ(cx, cy, r, fill):
        c.setFillColorRGB(*fill); c.circle(cx, cy, r, stroke=1, fill=1)
    def poly(pts, fill):
        p = c.beginPath(); p.moveTo(*pts[0])
        for q in pts[1:]: p.lineTo(*q)
        p.close(); c.setFillColorRGB(*fill); c.drawPath(p, stroke=1, fill=1)
    # kaki
    rr(35, 8, 12, 16, 4, PERAK); rr(53, 8, 12, 16, 4, PERAK)
    rr(33, 3, 15, 8, 4, MERAH); rr(52, 3, 15, 8, 4, MERAH)
    # lengan
    rr(17, 26, 13, 22, 6, BIRU); circ(23, 25, 6, PERAK)                 # kiri (bawah)
    c.saveState(); c.translate(70, 44); c.rotate(-35)
    rr(0, 0, 13, 24, 6, BIRU); c.restoreState()                         # kanan (diangkat)
    circ(88, 66, 6.5, PERAK)
    # badan
    rr(29, 20, 42, 33, 9, PERAK)
    rr(29, 26, 12, 24, 6, MERAH); rr(59, 26, 12, 24, 6, MERAH)
    circ(50, 38, 7, (0.55, 0.80, 0.95)); circ(50, 38, 2.8, (1, 0.9, 0.3))  # colour timer
    # kepala
    rr(45.5, 98, 9, 13, 4, PERAK)                                       # jambul
    circ(50, 74, 27, PERAK)
    poly([(30, 75), (44, 68.5), (45.5, 74), (34, 81)], (1, 0.93, 0.4))   # mata
    poly([(70, 75), (56, 68.5), (54.5, 74), (66, 81)], (1, 0.93, 0.4))
    circ(31, 63, 3.6, (1, 0.8, 0.82)); circ(69, 63, 3.6, (1, 0.8, 0.82))  # pipi
    c.setFillColorRGB(*LINE); c.setLineWidth(1.3)
    c.arc(44, 56, 56, 64, 200, 140)                                     # senyum
    c.restoreState()

# ---------- halaman ----------
def halaman(c, huruf):
    pts, W, H = HURUF[huruf]()
    semak(pts)
    cx0 = W_PG / 2 - W * mm / 2
    top = 203 * mm                                    # paras atas huruf (dari bawah halaman)
    # tajuk
    c.setFillColorRGB(0.12, 0.16, 0.22)
    c.setFont("Outfit-Bold", 34); c.drawCentredString(W_PG / 2, 270 * mm, "Jom Lekat Sticker Dot!")
    c.setFont("Outfit", 12.5); c.setFillColorRGB(0.3, 0.33, 0.38)
    c.drawCentredString(W_PG / 2, 259 * mm,
        "Bunyikan huruf dan lekatkan pelekat bulat pada ruangan yang disediakan.")
    # nama & tarikh
    c.setFont("Outfit", 12); c.setFillColorRGB(0.12, 0.16, 0.22)
    c.setStrokeColorRGB(0.12, 0.16, 0.22); c.setLineWidth(0.6)
    for lx, lab, ln in ((20 * mm, "Nama:", 85 * mm), (118 * mm, "Tarikh:", 72 * mm)):
        c.drawString(lx, 243 * mm, lab)
        w = pdfmetrics.stringWidth(lab, "Outfit", 12)
        c.line(lx + w + 3, 243 * mm, lx + w + 3 + ln - w - 3, 243 * mm)
    # contoh pelekat merah
    cxd, cyd = 20 * mm + D * mm / 2, 226 * mm
    c.setFillColorRGB(0.89, 0.15, 0.2); c.setStrokeColorRGB(0.89, 0.15, 0.2)
    c.circle(cxd, cyd, D * mm / 2, stroke=0, fill=1)
    c.setFillColorRGB(0.3, 0.33, 0.38); c.setFont("Outfit", 11)
    c.drawString(cxd + D * mm / 2 + 4 * mm, cyd - 1.5 * mm, "Contoh pelekat bulat 15 mm")
    # bulatan huruf: garisan hitam nipis, dalam putih kosong
    c.setStrokeColorRGB(0, 0, 0); c.setFillColorRGB(1, 1, 1); c.setLineWidth(0.5)
    for px, py in pts:
        c.circle(cx0 + px * mm, top - py * mm, D * mm / 2, stroke=1, fill=1)
    # Ultraman di penjuru kanan bawah
    ultraman(c, 160 * mm, 11 * mm, 38 * mm)
    # logo teks BacaBloom
    c.setFont("Outfit-Bold", 20)
    wa = pdfmetrics.stringWidth("Baca", "Outfit-Bold", 20); wb = pdfmetrics.stringWidth("Bloom", "Outfit-Bold", 20)
    x = W_PG / 2 - (wa + wb) / 2
    c.setFillColorRGB(0.12, 0.16, 0.22); c.drawString(x, 14 * mm, "Baca")
    c.setFillColorRGB(0.90, 0.35, 0.50); c.drawString(x + wa, 14 * mm, "Bloom")

if __name__ == "__main__":
    for h in (sys.argv[1:] or ["n"]):
        pdf = os.path.join(HERE, f"sticker-dot-{h}.pdf")
        c = canvas.Canvas(pdf, pagesize=A4); c.setTitle(f"Jom Lekat Sticker Dot! - {h} (BacaBloom)")
        halaman(c, h); c.showPage(); c.save()
        subprocess.run(["pdftoppm", "-r", "300", "-png", "-singlefile", pdf, pdf[:-4]], check=True)
        print("siap:", pdf)
