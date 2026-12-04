"""Jana PDF kad huruf (A4, 3 x 4 kad setiap muka surat) untuk dicetak dan digunting.
Jalankan: python3 jana_kad_huruf.py   ->  kad-huruf.pdf
Fon: Outfit Medium (OFL), huruf 'a' satu tingkat seperti kad di kelas.
"""
import os
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

HERE = os.path.dirname(os.path.abspath(__file__))
pdfmetrics.registerFont(TTFont("Outfit", os.path.join(HERE, "Outfit-Medium.ttf")))

# Bilangan salinan setiap kad (vokal diperbanyakkan kerana paling kerap digunakan)
VOKAL = {"a": 7, "i": 7, "u": 6, "e": 5, "o": 5}
KONSONAN = list("bcdfghjklmnpqrstvwyz")   # tanpa x
GANDA = set("bdklmnoprst") - set("o")   # konsonan lazim diberi 2 salinan
kad = []
for v, n in VOKAL.items():
    kad += [v] * n
for k in KONSONAN:
    kad += [k] * (2 if k in GANDA else 1)

# Digraf dan diftong (1 muka surat penuh, 12 kad)
DIGRAF = {"ng": 2, "ny": 2, "sy": 1, "kh": 1, "gh": 1,
          "ai": 2, "au": 2, "oi": 1}
COLS, ROWS = 3, 4
S = 64 * mm                              # sisi kad
W, H = A4
X0 = (W - COLS * S) / 2
Y0 = (H - ROWS * S) / 2
MERAH = (0.86, 0.16, 0.30)
BIRU = (0.22, 0.38, 0.68)
HITAM = (0.1, 0.1, 0.1)
FS = 150                                  # saiz huruf (pt)

per_page = COLS * ROWS
while len(kad) % per_page:              # genapkan muka surat sebelum digraf
    kad.append(None)
for d, n in DIGRAF.items():
    kad += [d] * n

c = canvas.Canvas(os.path.join(HERE, "kad-huruf.pdf"), pagesize=A4)
c.setTitle("Kad Huruf - Jom Baca")
for p in range(0, len(kad), per_page):
    for i, ch in enumerate(kad[p:p + per_page]):
        if ch is None:
            continue
        r, col = divmod(i, COLS)
        x = X0 + col * S
        y = H - Y0 - (r + 1) * S
        # garisan gunting (putus-putus merah muda)
        c.setStrokeColorRGB(0.93, 0.55, 0.62)
        c.setLineWidth(0.6)
        c.setDash(2.5, 2.5)
        c.rect(x, y, S, S, stroke=1, fill=0)
        # huruf
        base = y + S * 0.34
        # vokal (termasuk diftong) merah, konsonan (termasuk digraf) hitam
        c.setFillColorRGB(*(MERAH if set(ch) <= set("aeiou") else HITAM))
        fs = min(FS, 0.84 * S / pdfmetrics.stringWidth(ch, "Outfit", 1))
        c.setFont("Outfit", fs)
        c.drawCentredString(x + S / 2, base, ch)
        # garis tulis putus-putus biru
        c.setStrokeColorRGB(*BIRU)
        c.setLineWidth(0.9)
        c.setDash(3, 2)
        c.line(x + S * 0.2, base - 5, x + S * 0.8, base - 5)
    c.setFont("Helvetica", 7)
    c.setFillColorRGB(0.5, 0.5, 0.5)
    c.setDash()
    c.drawCentredString(W / 2, 7 * mm, f"Kad Huruf - muka surat {p // per_page + 1}")
    c.showPage()
c.save()
print(len(kad), "kad,", -(-len(kad) // per_page), "muka surat")
