#!/usr/bin/env python3
"""Meni "All you can eat", 80 x 153 cm, izabrani stil (Drvo i sneg) bez drvenog okvira,
sa vidljivijom strelicom nadole po sredini. Tri varijante boje strelice.

Pokretanje (iz ovog foldera):  python3 napravi_v3.py && DIR=izvoz3 node render.js
"""
import napravi as N
import napravi_v2 as V

IZVOZ = N.OVDE / "izvoz3"; IZVOZ.mkdir(exist_ok=True)
W, H = N.W, N.H

def strana(ime, telo):
    s = (f'<!DOCTYPE html><html lang="sr"><head><meta charset="utf-8"><style>{N.CSS}</style></head>'
         f'<body>{telo}{N.FIT_JS}</body></html>')
    (IZVOZ / f"{ime}.html").write_text(s, encoding="utf-8")
    print("napravljeno:", ime)

def strelica(x, y, w, h, boja, op_gore, op_dole):
    """Široka strelica po sredini; prozirnost raste odozgo nadole."""
    sw = w * .42; glava = w * .55
    d = f"M{(w-sw)/2:.1f},0 H{(w+sw)/2:.1f} V{h-glava:.1f} H{w:.1f} L{w/2:.1f},{h:.1f} L0,{h-glava:.1f} H{(w-sw)/2:.1f} Z"
    return (f'<svg class="abs" style="left:{x}mm;top:{y}mm" width="{w}mm" height="{h}mm" viewBox="0 0 {w} {h}">'
            f'<defs><linearGradient id="sg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity="{op_gore}"/>'
            f'<stop offset="1" stop-color="#fff" stop-opacity="{op_dole}"/></linearGradient>'
            f'<mask id="sm" maskUnits="userSpaceOnUse" x="-20" y="-20" width="{w+40}" height="{h+40}"><rect x="-20" y="-20" width="{w+40}" height="{h+40}" fill="url(#sg)"/></mask></defs>'
            f'<path d="{d}" fill="{boja}" stroke="{boja}" stroke-width="12" stroke-linejoin="round" mask="url(#sm)"/></svg>')

SEP = lambda i: ('<div style="display:flex;align-items:center;gap:6mm"><div style="flex:1;height:1.2mm;background:#E5CFAE"></div>'
                 '<svg viewBox="0 0 40 40" style="width:12mm;height:12mm"><g stroke="#C78D49" stroke-width="4" stroke-linecap="round">'
                 '<line x1="20" y1="4" x2="20" y2="36"/><line x1="6" y1="12" x2="34" y2="28"/><line x1="6" y1="28" x2="34" y2="12"/></g></svg>'
                 '<div style="flex:1;height:1.2mm;background:#E5CFAE"></div></div>')

def verzija(ime, boja, op_gore, op_dole, sev_boja, sev_op):
    telo = f'''<div class="nebo"></div>{N.sneg(70, 70, blok=[(50, 320, 750, 1430)])}{N.planine(H, 140, seed=17)}
{N.logo(190, 28, 420)}
<div class="abs" style="left:60mm;top:345mm;width:680mm;height:1065mm;border-radius:40mm;background:linear-gradient(180deg,#FFFBF5,#FBF1E2);box-shadow:0 8mm 26mm rgba(28,83,137,.18)"></div>
{N.snezna_kapa(70, 322, 660, 46, 21)}
{strelica(305, 585, 190, 760, boja, op_gore, op_dole)}
<div class="abs" style="left:110mm;top:395mm;width:580mm">{V.naslov("#8B5017", 132, font="T", sub="Salaš Ekspres · Kopaonik", sub_boja="#1C5389")}</div>
<div class="abs" style="left:110mm;top:600mm;width:580mm">{V.meni("#4A2709", "#1C5389", "#E5CFAE", "", vel=48, razmak=11, kv_boja="#8B5017", sep_html=SEP, visina=680)}</div>
{V.sevroni(360, 1310, 3, 80, sev_boja, sev_op[0], sev_op[1])}'''
    strana(ime, telo)

if __name__ == "__main__":
    for f in IZVOZ.glob("*"): f.unlink()
    verzija("A_strelica_braon", "#C78D49", .22, .34, "#C78D49", (.55, 1))
    verzija("B_strelica_svetlo_plava", "#63A3E0", .22, .34, "#63A3E0", (.55, 1))
    verzija("C_strelica_plava_jaca_ka_dnu", "#63A3E0", .06, .5, "#63A3E0", (.6, 1))
