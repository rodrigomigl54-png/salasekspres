#!/usr/bin/env python3
"""Komplet od 4 table po skici (mere u mm, širina x visina):
  1_cene_dole      780 x 2200  meni sa cenama, strelica pravo dole
  2_cene_desno     780 x 2200  meni sa cenama, strelica desno
  3_logo_desno     790 x 1000  samo logo i strelica desno
  4_logo_stepenice 500 x 800   samo logo i stepenice nadole ulevo

Pokretanje (iz ovog foldera):
  python3 napravi.py && DIR=../table_4/izvoz BEZPDF=1 node ../meni_80x153/render.js
(bez BEZPDF=1 pravi i PDF za štampu)
"""
import math, pathlib, sys
OVDE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(OVDE.parent / "meni_80x153"))
import napravi as N
import napravi_v2 as V

IZVOZ = OVDE / "izvoz"; IZVOZ.mkdir(exist_ok=True)
CSS0 = N.CSS
PLAVA, TAMNA, BRAON = "#63A3E0", "#1C5389", "#8B5017"

def tabla(ime, w, h, telo):
    css = CSS0.replace("size:800mm 1530mm", f"size:{w}mm {h}mm").replace("width:800mm;height:1530mm", f"width:{w}mm;height:{h}mm")
    assert f"size:{w}mm {h}mm" in css and f"width:{w}mm;height:{h}mm" in css
    N.W, N.H = w, h
    s = (f'<!DOCTYPE html><html lang="sr"><head><meta charset="utf-8"><style>{css}</style></head>'
         f'<body>{telo()}{N.FIT_JS}</body></html>')
    (IZVOZ / f"{ime}.html").write_text(s, encoding="utf-8")
    print("napravljeno:", ime, f"{w} x {h} mm")

def strelica(x0, y0, x1, y1, telo, glava, op=1.0, obrub=7):
    """Prava strelica od (x0,y0) do vrha (x1,y1), svetlo plava sa belim obrubom."""
    L = math.hypot(x1 - x0, y1 - y0); ug = math.degrees(math.atan2(y1 - y0, x1 - x0)); gl = glava * .8
    d = f"M0,{-telo/2} H{L-gl} V{-glava/2} L{L},0 L{L-gl},{glava/2} V{telo/2} H0 Z"
    return (f'<svg class="abs" style="left:0;top:0" width="{N.W}mm" height="{N.H}mm" viewBox="0 0 {N.W} {N.H}">'
            f'<path transform="translate({x0} {y0}) rotate({ug:.2f})" d="{d}" fill="{PLAVA}" fill-opacity="{op}" '
            f'stroke="#fff" stroke-width="{obrub}" stroke-linejoin="round"/></svg>')

SEP = lambda i: ('<div style="display:flex;align-items:center;gap:8mm"><div style="flex:1;height:1.5mm;background:#A9CBEE"></div>'
                 f'<svg viewBox="0 0 40 40" style="width:15mm;height:15mm"><g stroke="{BRAON}" stroke-width="4" stroke-linecap="round">'
                 '<line x1="20" y1="4" x2="20" y2="36"/><line x1="6" y1="12" x2="34" y2="28"/><line x1="6" y1="28" x2="34" y2="12"/></g></svg>'
                 '<div style="flex:1;height:1.5mm;background:#A9CBEE"></div></div>')

TEL = f'''<div class="abs" style="left:0;top:1985mm;width:100%;text-align:center">
 <div style="font-family:O;font-weight:600;font-size:30mm;letter-spacing:.16em;text-transform:uppercase;color:{BRAON}">Dostava · Delivery · Livrare</div>
 <div class="O" style="font-weight:700;font-size:86mm;color:{TAMNA};letter-spacing:.03em;margin-top:3mm;display:flex;align-items:center;justify-content:center;gap:16mm">
  <svg viewBox="3 3 18 18" style="width:58mm;height:58mm"><path fill="{TAMNA}" d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.1.4 2.3.6 3.6.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1A17 17 0 0 1 3 4c0-.6.4-1 1-1h3.5c.6 0 1 .4 1 1 0 1.3.2 2.5.6 3.6.1.3 0 .7-.2 1z"/></svg>065 345 0355</div></div>'''

def cene(smer):
    def telo():
        if smer == "dole":
            st = strelica(390, 800, 390, 1800, 96, 230, .45, 6) + V.sevroni(335, 1812, 3, 110, PLAVA, .55, 1)
            vrh, visina = 830, 900
        else:
            st = strelica(80, 1815, 700, 1815, 110, 250)
            vrh, visina = 790, 860
        return f'''<div class="nebo"></div>{N.sneg(70, 110, blok=[(45, 420, 735, 1960)])}{N.planine(N.H, 190, seed=17)}
{N.logo(130, 45, 520)}{st}
<div class="abs" style="left:65mm;top:450mm;width:650mm">{V.naslov(BRAON, 175, font="T", senka="#FFFFFF")}
 <div class="O" style="text-align:center;font-weight:700;font-size:80mm;letter-spacing:.12em;color:{TAMNA};margin-top:8mm">Downstairs</div>
 <div style="text-align:center;font-family:O;font-weight:600;font-size:28mm;letter-spacing:.14em;text-transform:uppercase;color:{PLAVA};margin-top:4mm">Salaš Ekspres · Kopaonik</div></div>
<div class="abs" style="left:80mm;top:{vrh}mm;width:620mm">{V.meni("#4A2709", TAMNA, "#A9CBEE", "", vel=58, razmak=20, kv_boja=BRAON, sep_html=SEP, visina=visina)}</div>
{TEL}'''
    return telo

def logo_desno():
    return f'''<div class="nebo"></div>{N.sneg(31, 70, blok=[(60, 60, 730, 860)])}{N.planine(N.H, 150, seed=17)}
{N.logo(75, 75, 640)}{strelica(95, 690, 700, 690, 130, 290, obrub=8)}'''

def stepenice(n=5, x0=70, y0=510, dno=775):
    """Stepenice koje silaze zdesna nalevo, sa snegom na svakom gazištu."""
    kx = (N.W - x0) / n; ky = (dno - y0) / n
    d = f"M{N.W+5},{N.H+5} V{y0}"; sneg = ""
    for i in range(n):
        xd = N.W + 5 if i == 0 else N.W - i * kx; xl = N.W - (i + 1) * kx; y = y0 + i * ky
        d += f" L{xd:.1f},{y:.1f} L{xl:.1f},{y:.1f}"
        sneg += f'<rect x="{xl-5:.1f}" y="{y-7:.1f}" width="{xd-xl+5+(6 if i==0 else 0):.1f}" height="14" rx="7" fill="#fff"/>'
    d += f" L{x0},{dno} L{-5},{dno} V{N.H+5} Z"
    sneg += f'<rect x="-10" y="{dno-7}" width="{x0+10}" height="14" rx="7" fill="#fff"/>'
    return (f'<svg class="abs" style="left:0;top:0" width="{N.W}mm" height="{N.H}mm" viewBox="0 0 {N.W} {N.H}">'
            f'<path d="{d}" fill="{BRAON}"/>{sneg}</svg>')

def logo_stepenice():
    return f'''<div class="nebo"></div>{N.sneg(12, 45, blok=[(35, 25, 465, 330)], smin=5, smax=15)}
{N.logo(40, 30, 420)}{stepenice()}{strelica(445, 372, 75, 600, 62, 140, obrub=6)}'''

if __name__ == "__main__":
    for f in IZVOZ.glob("*"): f.unlink()
    tabla("1_cene_dole", 780, 2200, cene("dole"))
    tabla("2_cene_desno", 780, 2200, cene("desno"))
    tabla("3_logo_desno", 790, 1000, logo_desno)
    tabla("4_logo_stepenice", 500, 800, logo_stepenice)
