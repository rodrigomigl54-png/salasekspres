#!/usr/bin/env python3
"""Meni "All you can eat", 80 x 153 cm: izabrani stil, bez ikakve table i bele pozadine.
Slova stoje direktno na snežnom nebu, strelica nadole po sredini. Više varijanti strelice.

Pokretanje (iz ovog foldera):  python3 napravi_v4.py && DIR=izvoz4 node render.js
"""
import napravi as N
import napravi_v2 as V
from napravi_v3 import strelica

IZVOZ = N.OVDE / "izvoz4"; IZVOZ.mkdir(exist_ok=True)
W, H = N.W, N.H

def strana(ime, telo):
    s = (f'<!DOCTYPE html><html lang="sr"><head><meta charset="utf-8"><style>{N.CSS}</style></head>'
         f'<body>{telo}{N.FIT_JS}</body></html>')
    (IZVOZ / f"{ime}.html").write_text(s, encoding="utf-8")
    print("napravljeno:", ime)

SEP = lambda i: ('<div style="display:flex;align-items:center;gap:6mm"><div style="flex:1;height:1.2mm;background:#A9CBEE"></div>'
                 '<svg viewBox="0 0 40 40" style="width:12mm;height:12mm"><g stroke="#8B5017" stroke-width="4" stroke-linecap="round">'
                 '<line x1="20" y1="4" x2="20" y2="36"/><line x1="6" y1="12" x2="34" y2="28"/><line x1="6" y1="28" x2="34" y2="12"/></g></svg>'
                 '<div style="flex:1;height:1.2mm;background:#A9CBEE"></div></div>')

def strelica_obrub(x, y, w, h, boja, obrub):
    sw = w * .42; glava = w * .55
    d = f"M{(w-sw)/2:.1f},0 H{(w+sw)/2:.1f} V{h-glava:.1f} H{w:.1f} L{w/2:.1f},{h:.1f} L0,{h-glava:.1f} H{(w-sw)/2:.1f} Z"
    return (f'<svg class="abs" style="left:{x-10}mm;top:{y-10}mm" width="{w+20}mm" height="{h+20}mm" viewBox="-10 -10 {w+20} {h+20}">'
            f'<path d="{d}" fill="{boja}" fill-opacity=".45" stroke="{obrub}" stroke-width="5" stroke-linejoin="round"/></svg>')

def verzija(ime, str_html, sev_boja, sev_op=(.55, 1)):
    telo = f'''<div class="nebo"></div>{N.sneg(70, 75, blok=[(60, 330, 740, 1420)])}{N.planine(H, 140, seed=17)}
{N.logo(190, 28, 420)}
{str_html}
<div class="abs" style="left:90mm;top:370mm;width:620mm">{V.naslov("#8B5017", 140, font="T", senka="#FFFFFF")}<div class="O" style="text-align:center;font-weight:700;font-size:58mm;letter-spacing:.12em;color:#1C5389;margin-top:6mm">Downstairs</div><div style="text-align:center;font-family:O;font-weight:600;font-size:22mm;letter-spacing:.14em;text-transform:uppercase;color:#63A3E0;margin-top:3mm">Salaš Ekspres · Kopaonik</div></div>
<div class="abs" style="left:100mm;top:640mm;width:600mm">{V.meni("#4A2709", "#1C5389", "#A9CBEE", "", vel=50, razmak=12, kv_boja="#8B5017", sep_html=SEP, visina=620)}</div>
{V.sevroni(360, 1272, 3, 80, sev_boja, sev_op[0], sev_op[1])}
<div class="abs" style="left:0;top:1382mm;width:800mm;text-align:center">
 <div style="font-family:O;font-weight:600;font-size:24mm;letter-spacing:.16em;text-transform:uppercase;color:#8B5017">Dostava · Delivery · Livrare</div>
 <div class="O" style="font-weight:700;font-size:66mm;color:#1C5389;letter-spacing:.03em;margin-top:2mm;display:flex;align-items:center;justify-content:center;gap:9mm">
  <svg viewBox="0 0 24 24" style="width:46mm;height:46mm"><path fill="#1C5389" d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.1.4 2.3.6 3.6.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1A17 17 0 0 1 3 4c0-.6.4-1 1-1h3.5c.6 0 1 .4 1 1 0 1.3.2 2.5.6 3.6.1.3 0 .7-.2 1z"/></svg>065 345 0355</div></div>'''
    strana(ime, telo)

if __name__ == "__main__":
    for f in IZVOZ.glob("*"): f.unlink()
    verzija("A_braon_strelica", strelica(305, 630, 190, 640, "#C78D49", .32, .45), "#C78D49")
    verzija("B_svetlo_plava_strelica", strelica(305, 630, 190, 640, "#63A3E0", .38, .5), "#63A3E0")
    verzija("C_plava_jaca_ka_dnu", strelica(305, 630, 190, 640, "#63A3E0", .08, .7), "#63A3E0")
    verzija("D_plava_sa_belim_obrubom", strelica_obrub(305, 630, 190, 640, "#63A3E0", "#FFFFFF"), "#63A3E0")
