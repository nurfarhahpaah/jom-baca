"""Susun 36 halaman A4 menjadi booklet, cetak dua muka 'flip on short edge', lipat dua.
  python3 susun_booklet.py A3   -> helaian A3, buku A4, bulatan kekal 15 mm
  python3 susun_booklet.py A4   -> helaian A4, buku A5, semua dikecilkan 70.7% (bulatan ~10.6 mm)
"""
import os, sys
from pypdf import PdfReader, PdfWriter, PageObject, Transformation
HERE = os.path.dirname(os.path.abspath(__file__))
src = PdfReader(os.path.join(HERE, "jom-lekat-sticker-dot-buku1-6.pdf"))
n = len(src.pages); assert n % 4 == 0
A4W, A4H = float(src.pages[0].mediabox.width), float(src.pages[0].mediabox.height)
JENIS = (sys.argv[1] if len(sys.argv) > 1 else "A3").upper()
K = 1.0 if JENIS == "A3" else A4H / (A4W * 2) * 1.0   # A4: skala = 210/297
if JENIS == "A4": K = A4W / A4H                      # 0.7071
PW, PHT = A4W * K, A4H * K                           # saiz satu halaman dalam helaian
out = PdfWriter()
def sisi(kiri, kanan):
    pg = PageObject.create_blank_page(width=PW * 2, height=PHT)
    pg.merge_transformed_page(src.pages[kiri - 1], Transformation().scale(K, K))
    pg.merge_transformed_page(src.pages[kanan - 1], Transformation().scale(K, K).translate(tx=PW))
    out.add_page(pg)
for k in range(n // 4):
    sisi(n - 2 * k, 2 * k + 1)          # depan
    sisi(2 * k + 2, n - 2 * k - 1)      # belakang
out.add_metadata({"/Title": f"JOM LEKAT STICKER DOT! - Booklet helaian {JENIS}"})
f = os.path.join(HERE, f"jom-lekat-sticker-dot-booklet-{JENIS}.pdf")
out.write(f); print(f, len(out.pages), "sisi =", len(out.pages) // 2, f"helaian {JENIS}")
