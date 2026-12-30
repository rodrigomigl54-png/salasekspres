#!/usr/bin/env python3
"""Proba: svaku nalepnicu "zalepi" na fotografije mesta i složi pregled po stilu u izvoz/pregled_*.jpg"""
import glob, pathlib
from PIL import Image, ImageDraw, ImageFont, ImageFilter
OVDE = pathlib.Path(__file__).resolve().parent
IZ = OVDE / "izvoz"
FB = ImageFont.truetype(str(OVDE / "font_pregled.ttf"), 44)
FS = ImageFont.truetype(str(OVDE / "font_pregled.ttf"), 30)

def koef(src, dst):
    import numpy as np
    A = []; B = []
    for (x, y), (u, v) in zip(dst, src):
        A.append([x, y, 1, 0, 0, 0, -u * x, -u * y]); B.append(u)
        A.append([0, 0, 0, x, y, 1, -v * x, -v * y]); B.append(v)
    return list(np.linalg.solve(np.array(A, float), np.array(B, float)))

def bil(q, u, v):
    (x0, y0), (x1, y1), (x2, y2), (x3, y3) = q  # TL TR BR BL
    tx, ty = x0 + (x1 - x0) * u, y0 + (y1 - y0) * u
    bx, by = x3 + (x2 - x3) * u, y3 + (y2 - y3) * u
    return (tx + (bx - tx) * v, ty + (by - ty) * v)

S = 1659 / 1500
# staklo: levo krilo kliznih vrata (~1000 x 2100 mm); vrata: drveno krilo (~800 x 1750 mm vidljivo)
STAKLO = [(522 * S, 368 * S), (972 * S, 412 * S), (938 * S, 1518 * S), (605 * S, 1545 * S)]
VRATA = [(262 * S, 0), (1488 * S, 60 * S), (1196 * S, 1700 * S), (432 * S, 1712 * S)]

def zalepi(foto, nal, quad, fiz_w, fiz_h, w_mm, h_mm, cu, cv, mraz=False):
    base = Image.open(foto).convert("RGBA")
    du, dv = w_mm / fiz_w, h_mm / fiz_h
    u0, v0 = cu - du / 2, cv - dv / 2
    dst = [bil(quad, u0, v0), bil(quad, u0 + du, v0), bil(quad, u0 + du, v0 + dv), bil(quad, u0, v0 + dv)]
    st = Image.open(nal).convert("RGBA")
    if mraz:
        a = st.split()[3].point(lambda p: int(p * .82)); st.putalpha(a)
    w, h = st.size
    src = [(0, 0), (w, 0), (w, h), (0, h)]
    tr = st.transform(base.size, Image.PERSPECTIVE, koef(src, dst), Image.BICUBIC)
    base.alpha_composite(tr)
    return base.convert("RGB")

STIL = {"1_klasik": "Klasik", "2_strelica": "Strelica (isečena u obliku strelice)", "3_mraz_staklo": "Mraz: samo belo, kao planine na staklu",
        "4_drveni_putokaz": "Drveni putokaz sa snegom", "5_znak": "Znak + tabla sa logom", "6_stope_u_snegu": "Stope u snegu",
        "7_traka": "Traka sa ševronima"}
for kl, naziv in STIL.items():
    d, dl = IZ / f"{kl}_desno.png", IZ / f"{kl}_dole.png"
    import re
    def mm(n):
        h = (IZ / n).read_text(); m = re.search(r"@page\{size:([\d.]+)mm ([\d.]+)mm", h); return float(m[1]), float(m[2])
    wd, hd = mm(f"{kl}_desno.html"); wl, hl = mm(f"{kl}_dole.html")
    mraz = "mraz" in kl
    m1 = zalepi(OVDE / "mesto_staklo.jpg", d, STAKLO, 1000, 2100, wd, hd, 0.5, 0.30, mraz)
    m2 = zalepi(OVDE / "mesto_vrata.jpg", dl, VRATA, 820, 1750, wl, hl, 0.6, 0.06 + hl / 1750 / 2 , mraz)
    C = Image.new("RGB", (2600, 2050), "#EEF2F6"); dr = ImageDraw.Draw(C)
    dr.text((50, 30), naziv, font=FB, fill="#1C5389")
    pozd = "#55606B" if mraz else "#D5DEE8"
    for i, (f, opis) in enumerate([(d, f"Staklo, strelica desno · {wd:.0f} x {hd:.0f} mm"), (dl, f"Vrata, strelica dole · {wl:.0f} x {hl:.0f} mm")]):
        x0, w0 = (50, 1560) if i == 0 else (1660, 890)
        dr.rounded_rectangle((x0, 110, x0 + w0, 900), 18, fill=pozd)
        im = Image.open(f).convert("RGBA"); im.thumbnail((w0 - 60, 720))
        C.paste(im, (x0 + (w0 - im.width) // 2, 130 + (720 - im.height) // 2), im)
        dr.text((x0, 912), opis, font=FS, fill="#4C5A68")
    for i, m in enumerate([m1, m2]):
        m.thumbnail((1220, 1000)); x = 50 + i * 1300
        C.paste(m, (x + (1220 - m.width) // 2, 980))
    C.save(IZ / f"pregled_{kl}.jpg", quality=88)
    print("pregled", kl)
