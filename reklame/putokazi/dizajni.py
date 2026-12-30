#!/usr/bin/env python3
"""Čist pregled dizajna (bez probe na fotografijama): izvoz/dizajn_*.jpg"""
import pathlib
from PIL import Image, ImageDraw, ImageFont
OVDE = pathlib.Path(__file__).resolve().parent; IZ = OVDE / "izvoz"
F = ImageFont.truetype(str(OVDE / "font_pregled.ttf"), 46)
STIL = {"1_klasik": "1 · Klasik", "2_strelica": "2 · Strelica", "3_mraz_staklo": "3 · Mraz",
        "4_drveni_putokaz": "4 · Drveni putokaz", "5_znak": "5 · Znak", "6_stope_u_snegu": "6 · Stope u snegu", "7_traka": "7 · Traka"}
for kl, naziv in STIL.items():
    tamno = "mraz" in kl
    C = Image.new("RGB", (3000, 1500), "#4F5B67" if tamno else "#E9EEF3"); d = ImageDraw.Draw(C)
    d.text((70, 50), naziv, font=F, fill="#FFFFFF" if tamno else "#1C5389")
    for f, (x0, w0) in ((IZ / f"{kl}_desno.png", (70, 1900)), (IZ / f"{kl}_dole.png", (2050, 880))):
        im = Image.open(f).convert("RGBA"); im.thumbnail((w0, 1260), Image.LANCZOS)
        C.paste(im, (x0 + (w0 - im.width) // 2, 160 + (1280 - im.height) // 2), im)
    C.save(IZ / f"dizajn_{kl}.jpg", quality=92); print(kl)
