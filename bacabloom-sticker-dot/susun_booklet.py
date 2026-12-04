"""Susun 36 halaman A4 menjadi booklet: helaian A3 landskap (2 halaman A4 sebelah-menyebelah),
cetak dua muka 'flip on short edge', lipat dua -> buku A4. Saiz bulatan kekal 15 mm (tiada pengecilan).
"""
import os
from pypdf import PdfReader, PdfWriter, PageObject, Transformation
HERE = os.path.dirname(os.path.abspath(__file__))
src = PdfReader(os.path.join(HERE, "jom-lekat-sticker-dot-buku1-6.pdf"))
n = len(src.pages); assert n % 4 == 0
A4W, A4H = src.pages[0].mediabox.width, src.pages[0].mediabox.height
out = PdfWriter()
def sisi(kiri, kanan):
    pg = PageObject.create_blank_page(width=A4W * 2, height=A4H)
    pg.merge_transformed_page(src.pages[kiri - 1], Transformation())
    pg.merge_transformed_page(src.pages[kanan - 1], Transformation().translate(tx=float(A4W)))
    out.add_page(pg)
for k in range(n // 4):
    sisi(n - 2 * k, 2 * k + 1)          # depan
    sisi(2 * k + 2, n - 2 * k - 1)      # belakang
out.add_metadata({"/Title": "JOM LEKAT STICKER DOT! - Booklet A3 (lipat jadi A4)"})
f = os.path.join(HERE, "jom-lekat-sticker-dot-booklet-A3.pdf")
out.write(f); print(f, len(out.pages), "sisi =", len(out.pages) // 2, "helaian A3")
