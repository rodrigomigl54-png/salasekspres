#!/usr/bin/env python3
"""Meni "All you can eat", konačna razmera 79 x 220 cm (790 x 2200 mm).
Slova direktno na snežnom nebu, strelica po sredini, telefon za dostavu skroz dole.
Dve vrste:  dole        - strelica pravo nadole
            dole_levo   - za stepenice: strelica ide nadole pa skreće levo ka lokalu
Četiri boje strelice (A-D).

Pokretanje (iz ovog foldera):  python3 napravi_79x220.py && DIR=izvoz_79x220 DPI=100 node render.js
"""
import napravi as N
N.W, N.H = 790, 2200
N.CSS = N.CSS.replace("@page{size:800mm 1530mm;margin:0}", "@page{size:790mm 2200mm;margin:0}").replace(
    "html,body{width:800mm;height:1530mm;", "html,body{width:790mm;height:2200mm;")
import napravi_v2 as V

IZVOZ = N.OVDE / "izvoz_79x220"; IZVOZ.mkdir(exist_ok=True)
W, H = N.W, N.H
CX = W / 2

def strana(ime, telo):
    s = (f'<!DOCTYPE html><html lang="sr"><head><meta charset="utf-8"><style>{N.CSS}</style></head>'
         f'<body>{telo}{N.FIT_JS}</body></html>')
    (IZVOZ / f"{ime}.html").write_text(s, encoding="utf-8")
    print("napravljeno:", ime)

SEP = lambda i: ('<div style="display:flex;align-items:center;gap:8mm"><div style="flex:1;height:1.5mm;background:#A9CBEE"></div>'
                 '<svg viewBox="0 0 40 40" style="width:15mm;height:15mm"><g stroke="#8B5017" stroke-width="4" stroke-linecap="round">'
                 '<line x1="20" y1="4" x2="20" y2="36"/><line x1="6" y1="12" x2="34" y2="28"/><line x1="6" y1="28" x2="34" y2="12"/></g></svg>'
                 '<div style="flex:1;height:1.5mm;background:#A9CBEE"></div></div>')

# boje strelice: (boja, prozirnost gore, prozirnost dole, beli obrub)
BOJE = {
    "A_braon": ("#C78D49", .34, .46, False),
    "B_svetlo_plava": ("#63A3E0", .4, .52, False),
    "C_plava_jaca_ka_dnu": ("#63A3E0", .08, .72, False),
    "D_plava_beli_obrub": ("#63A3E0", .45, .45, True),
}

def svg_strelica(oblik, boja, op_g, op_d, obrub, y0, y1):
    """Strelica kao jedan oblik (bez preklapanja), prozirnost ide odozgo nadole."""
    t = 96  # debljina tela
    if oblik == "dole":
        g = 230
        d = (f"M{CX-t/2},{y0} H{CX+t/2} V{y1-g*.8} H{CX+g/2} L{CX},{y1} L{CX-g/2},{y1-g*.8} H{CX-t/2} Z")
    else:  # dole pa levo
        r = 120; yk = y1  # yk = visina horizontalnog dela (sredina)
        g = 230; xg = 70  # vrh strelice levo
        d = (f"M{CX-t/2},{y0} H{CX+t/2} V{yk-r+t/2} "
             f"A{r+t/2},{r+t/2} 0 0 1 {CX+t/2-r-t/2},{yk+t/2} "
             f"H{xg+g*.8} V{yk+g/2} L{xg},{yk} L{xg+g*.8},{yk-g/2} V{yk-t/2} "
             f"H{CX-t/2-r+t/2} A{r-t/2},{r-t/2} 0 0 0 {CX-t/2},{yk-r+t/2} Z")
    ob = f'<path d="{d}" fill="none" stroke="#FFFFFF" stroke-width="6" stroke-linejoin="round"/>' if obrub else ""
    return (f'<svg class="abs" style="left:0;top:0" width="{W}mm" height="{H}mm" viewBox="0 0 {W} {H}">'
            f'<defs><linearGradient id="sg" gradientUnits="userSpaceOnUse" x1="0" y1="{y0}" x2="0" y2="{y1}">'
            f'<stop offset="0" stop-color="#fff" stop-opacity="{op_g}"/><stop offset="1" stop-color="#fff" stop-opacity="{op_d}"/></linearGradient>'
            f'<mask id="sm" maskUnits="userSpaceOnUse" x="0" y="0" width="{W}" height="{H}"><rect width="{W}" height="{H}" fill="url(#sg)"/></mask></defs>'
            f'<path d="{d}" fill="{boja}" stroke="{boja}" stroke-width="12" stroke-linejoin="round" mask="url(#sm)"/>{ob}</svg>')

def sevroni_levo_dole(x, y, n, vel, boja):
    out = ""
    for i in range(n):
        op = .5 + .5 * i / max(1, n - 1)
        out += (f'<svg viewBox="0 0 100 50" style="width:{vel}mm;height:{vel/2}mm;display:block;opacity:{op:.2f};margin-left:-{vel*.28:.1f}mm">'
                f'<polyline points="10,8 50,42 90,8" fill="none" stroke="{boja}" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/></svg>')
    return f'<div class="abs" style="left:{x}mm;top:{y}mm;display:flex;transform:rotate(45deg)">{out}</div>'

TEL = f'''<div class="abs" style="left:0;top:1985mm;width:{W}mm;text-align:center">
 <div style="font-family:O;font-weight:600;font-size:30mm;letter-spacing:.16em;text-transform:uppercase;color:#8B5017">Dostava · Delivery · Livrare</div>
 <div class="O" style="font-weight:700;font-size:86mm;color:#1C5389;letter-spacing:.03em;margin-top:3mm;display:flex;align-items:center;justify-content:center;gap:10mm">
  <svg viewBox="3 3 18 18" style="width:58mm;height:58mm"><path fill="#1C5389" d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.1.4 2.3.6 3.6.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1A17 17 0 0 1 3 4c0-.6.4-1 1-1h3.5c.6 0 1 .4 1 1 0 1.3.2 2.5.6 3.6.1.3 0 .7-.2 1z"/></svg>065 345 0355</div></div>'''

def verzija(ime, oblik, boja, op_g, op_d, obrub):
    if oblik == "dole":
        st = svg_strelica("dole", boja, op_g, op_d, obrub, 800, 1800) + V.sevroni(CX - 55, 1808, 3, 110, boja, .55, 1)
    else:
        st = svg_strelica("dole_levo", boja, op_g, op_d, obrub, 800, 1840)
    telo = f'''<div class="nebo"></div>{N.sneg(70, 110, blok=[(50, 420, 740, 1960)])}{N.planine(H, 190, seed=17)}
{N.logo(135, 45, 520)}
{st}
<div class="abs" style="left:70mm;top:450mm;width:650mm">{V.naslov("#8B5017", 175, font="T", senka="#FFFFFF")}
 <div class="O" style="text-align:center;font-weight:700;font-size:80mm;letter-spacing:.12em;color:#1C5389;margin-top:8mm">Downstairs</div>
 <div style="text-align:center;font-family:O;font-weight:600;font-size:28mm;letter-spacing:.14em;text-transform:uppercase;color:#63A3E0;margin-top:4mm">Salaš Ekspres · Kopaonik</div></div>
<div class="abs" style="left:85mm;top:830mm;width:620mm">{V.meni("#4A2709", "#1C5389", "#A9CBEE", "", vel=58, razmak=20, kv_boja="#8B5017", sep_html=SEP, visina=900)}</div>
{TEL}'''
    strana(ime, telo)

if __name__ == "__main__":
    for f in IZVOZ.glob("*"): f.unlink()
    for oblik in ("dole", "dole_levo"):
        for k, (b, og, od, ob) in BOJE.items():
            verzija(f"{oblik}_{k}", oblik, b, og, od, ob)
