#!/usr/bin/env python3
"""Meni "All you can eat", 80 x 153 cm, druga runda: više stilova po izabranom rasporedu,
sa diskretnom strelicom nadole kroz meni (tabla ide na vrata kod stepenica).

Pokretanje (iz ovog foldera):  python3 napravi_v2.py && DIR=izvoz2 node render.js
"""
import pathlib, random
import napravi as N

IZVOZ = N.OVDE / "izvoz2"; IZVOZ.mkdir(exist_ok=True)
W, H = N.W, N.H

# ------------------------------------------------------------------ sadržaj (cene konačne)
SEK = [
    [("Doručak", "850", "din"), ("Ručak", "1.800", "din"), ("Večera", "1.800", "din")],
    [("Pinsa", "1.190–1.490", "din"), ("Grill pile celo", "3.500", "din")],
    [("Pekara", None, None), ("Kolači Stamenković", None, None)],
    [("Pansion", "35", "€"), ("Polupansion", "24", "€")],
]

def strana(ime, telo, css=""):
    s = (f'<!DOCTYPE html><html lang="sr"><head><meta charset="utf-8"><style>{N.CSS}{css}</style></head>'
         f'<body>{telo}{N.FIT_JS}</body></html>')
    (IZVOZ / f"{ime}.html").write_text(s, encoding="utf-8")
    print("napravljeno:", ime)

def kvacica(boja, vel=34):
    return (f'<svg viewBox="0 0 24 24" style="width:{vel}mm;height:{vel}mm;display:block"><polyline points="4,12.5 9.5,18 20,6.5" '
            f'fill="none" stroke="{boja}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg>')

def meni(ime_boja, cena_boja, tacke, sep, font="O", vel=46, razmak=10, kv_boja=None, sep_html=None, sirina=None, visina=None):
    """Lista stavki. font O = Oswald veliko (kao izabrani dizajn), M = Montserrat.
    visina: lista se ravnomerno raširi na tu visinu (mm)."""
    st = "font-family:O;font-weight:600;text-transform:uppercase" if font == "O" else "font-family:M;font-weight:800"
    delovi = []
    for i, sek in enumerate(SEK):
        if i: delovi.append(sep_html(i) if sep_html else f'<div style="height:0;border-top:1.4mm dashed {sep}"></div>')
        g = ""
        for n, c, v in sek:
            if c:
                desno = f'<span style="font-family:O;font-weight:700;color:{cena_boja};white-space:nowrap">{c}<span style="font-size:.62em;margin-left:.18em">{v}</span></span>'
            else:
                desno = kvacica(kv_boja or cena_boja, vel * .78)
            g += (f'<div style="display:flex;align-items:baseline;{st};font-size:{vel}mm;line-height:1.08;color:{ime_boja}">'
                  f'<span style="white-space:nowrap">{n}</span><span style="flex:1;margin:0 5mm;border-bottom:1.5mm dotted {tacke};transform:translateY(-2.5mm)"></span>{desno}</div>')
        delovi.append(f'<div style="display:flex;flex-direction:column;gap:{razmak}mm">{g}</div>')
    raspored = (f"display:flex;flex-direction:column;justify-content:space-evenly;height:{visina}mm" if visina
                else f"display:flex;flex-direction:column;gap:{razmak*1.6}mm")
    return f'<div style="{raspored};{f"width:{sirina}mm" if sirina else ""}">{"".join(delovi)}</div>'

def naslov(boja, vel_max=150, font="O", sub=None, sub_boja="#63A3E0", senka=None):
    sh = f";text-shadow:0 1.6mm 0 {senka}" if senka else ""
    f = 'class="O" style="font-weight:700"' if font == "O" else 'class="T"'
    s = f'<div style="text-align:center"><div {f}><span class="fit" data-max="{vel_max}" style="font-size:100mm;color:{boja}{sh}">All you can eat</span></div>'
    if sub: s += f'<div style="font-family:O;font-weight:600;font-size:24mm;letter-spacing:.14em;text-transform:uppercase;color:{sub_boja};margin-top:4mm">{sub}</div>'
    return s + "</div>"

# ---------------------------------------------------------------- strelice (vidljive, ali ne u centru pažnje)
def strelica_vodeni_zig(x, y, w, h, boja, op):
    """Velika blaga strelica iza menija."""
    sw = w * .42; glava = w * .55
    d = (f"M{(w-sw)/2:.1f},0 H{(w+sw)/2:.1f} V{h-glava:.1f} H{w:.1f} L{w/2:.1f},{h:.1f} L0,{h-glava:.1f} H{(w-sw)/2:.1f} Z")
    return (f'<svg class="abs" style="left:{x}mm;top:{y}mm;opacity:{op}" width="{w}mm" height="{h}mm" viewBox="0 0 {w} {h}">'
            f'<path d="{d}" fill="{boja}" stroke="{boja}" stroke-width="10" stroke-linejoin="round"/></svg>')

def strelica_linija(x, y, h, boja, deb=4, tacke=True):
    """Tanka linija nadole sa vrhom strelice (kao staza)."""
    crt = f'stroke-dasharray="0.1 {deb*3.2}"' if tacke else ""
    return (f'<svg class="abs" style="left:{x-20}mm;top:{y}mm" width="40mm" height="{h}mm" viewBox="0 0 40 {h}">'
            f'<line x1="20" y1="0" x2="20" y2="{h-14}" stroke="{boja}" stroke-width="{deb}" stroke-linecap="round" {crt}/>'
            f'<polyline points="6,{h-22} 20,{h-6} 34,{h-22}" fill="none" stroke="{boja}" stroke-width="{deb}" stroke-linecap="round" stroke-linejoin="round"/></svg>')

def sevroni(x, y, n, vel, boja, op0=.3, op1=1):
    out = ""
    for i in range(n):
        op = op0 + (op1 - op0) * i / max(1, n - 1)
        out += (f'<svg viewBox="0 0 100 50" style="width:{vel}mm;height:{vel/2}mm;display:block;opacity:{op:.2f};margin-top:-{vel*.12:.1f}mm">'
                f'<polyline points="10,8 50,42 90,8" fill="none" stroke="{boja}" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/></svg>')
    return f'<div class="abs" style="left:{x}mm;top:{y}mm">{out}</div>'

def staza(boja, y0, y1, seed=3):
    """Ski-staza (isprekidana krivudava linija) koja vodi nadole i završava strelicom."""
    r = random.Random(seed); x = 60; y = y0; d = f"M{x},{y}"
    korak = (y1 - y0 - 40) / 4
    for i in range(4):
        nx = 740 if i % 2 == 0 else 60
        d += f" C{x},{y+korak*.6:.0f} {nx},{y+korak*.4:.0f} {nx},{y+korak:.0f}"; x = nx; y += korak
    d += f" L{x},{y1-20}"
    return (f'<svg class="abs" style="left:0;top:0" width="{W}mm" height="{H}mm" viewBox="0 0 {W} {H}">'
            f'<path d="{d}" fill="none" stroke="{boja}" stroke-width="5" stroke-dasharray="14 12" stroke-linecap="round"/>'
            f'<polyline points="{x-22},{y1-36} {x},{y1-12} {x+22},{y1-36}" fill="none" stroke="{boja}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/></svg>')

POZ = lambda: f'<div class="nebo"></div>'

# ================================================================== 1 BELA KARTICA (najbliže izabranom)
def bela_kartica():
    telo = f'''{POZ()}{N.sneg(44, 70, blok=[(80, 330, 720, 1440)])}{N.planine(H, 150, seed=11)}
{N.logo(190, 28, 420)}
<div class="abs" style="left:80mm;top:340mm;width:640mm;height:1080mm;background:#fff;border-radius:34mm;box-shadow:0 8mm 24mm rgba(28,83,137,.22),inset 0 0 0 3mm #fff,inset 0 0 0 4.6mm #D3E7F9"></div>
{N.snezna_kapa(96, 318, 608, 40, 5)}
{strelica_vodeni_zig(300, 560, 200, 800, "#63A3E0", .09)}
<div class="abs" style="left:130mm;top:390mm;width:540mm">{naslov("#1C5389", 130, sub="Salaš Ekspres · Kopaonik")}</div>
<div class="abs" style="left:130mm;top:590mm;width:540mm">{meni("#1C3550", "#1C5389", "#A9CBEE", "#D3E7F9", vel=50, razmak=12, kv_boja="#63A3E0", visina=720)}</div>
{sevroni(355, 1338, 3, 90, "#63A3E0", .25, .7)}'''
    strana("1_bela_kartica", telo)

# ================================================================== 2 STAZA (meni na nebu, ski-staza vodi nadole)
def staza_stil():
    telo = f'''{POZ()}{N.sneg(52, 70, blok=[(60, 300, 740, 1380)])}{N.planine(H, 190, seed=3)}
{staza("#63A3E0", 330, 1450, 7)}
{N.logo(190, 28, 420)}
<div class="abs" style="left:70mm;top:330mm;width:660mm;height:1060mm;border-radius:40mm;background:rgba(255,255,255,.82);box-shadow:0 0 0 3mm rgba(255,255,255,.6)"></div>
<div class="abs" style="left:110mm;top:370mm;width:580mm">{naslov("#1C5389", 135, font="T", senka="#fff", sub="Salaš Ekspres · Kopaonik", sub_boja="#8B5017")}</div>
<div class="abs" style="left:110mm;top:585mm;width:580mm">{meni("#1C5389", "#8B5017", "#A9CBEE", "#A9CBEE", font="M", vel=44, razmak=14, kv_boja="#63A3E0", visina=760)}</div>'''
    strana("2_ski_staza", telo)

# ================================================================== 3 PLAVA TABLA (tamna tabla, sveže na svetloj pozadini)
def plava_tabla():
    telo = f'''{POZ()}{N.sneg(61, 70, blok=[(60, 320, 740, 1420)])}{N.planine(H, 150, seed=13)}
{N.logo(190, 28, 420)}
<div class="abs" style="left:60mm;top:330mm;width:680mm;height:1080mm;border-radius:36mm;background:radial-gradient(120% 80% at 30% 10%,#2266A6 0%,#1C5389 45%,#143F6B 100%);box-shadow:0 10mm 26mm rgba(14,34,54,.35),inset 0 0 0 4mm rgba(255,255,255,.9),inset 0 0 0 6mm #63A3E0"></div>
{N.snezna_kapa(76, 308, 648, 42, 9)}
{strelica_linija(108, 600, 780, "#63A3E0", 5)}
<div class="abs" style="left:120mm;top:385mm;width:560mm">{naslov("#FFFFFF", 130, sub="Salaš Ekspres · Kopaonik", sub_boja="#F1D29F")}</div>
<div class="abs" style="left:150mm;top:590mm;width:540mm">{meni("#FFFFFF", "#F1D29F", "rgba(255,255,255,.35)", "rgba(255,255,255,.3)", vel=50, razmak=12, kv_boja="#63A3E0", visina=760)}</div>'''
    strana("3_plava_tabla", telo)

# ================================================================== 4 DRVO I SNEG (krem tabla u drvenom ramu)
def drvo():
    ram = ("background:repeating-linear-gradient(90deg,rgba(60,30,8,0) 0 9mm,rgba(60,30,8,.14) 9mm 10mm,rgba(0,0,0,0) 10mm 19mm,rgba(255,220,170,.08) 19mm 21mm),"
           "linear-gradient(180deg,#A8661F,#8B5017 60%,#6E3D10)")
    sep = lambda i: f'<div style="display:flex;align-items:center;gap:6mm;color:#C78D49"><div style="flex:1;height:1.2mm;background:#E5CFAE"></div>{"<svg viewBox=&quot;0 0 40 40&quot; style=&quot;width:12mm;height:12mm&quot;><g stroke=&quot;#C78D49&quot; stroke-width=&quot;4&quot; stroke-linecap=&quot;round&quot;><line x1=20 y1=4 x2=20 y2=36 /><line x1=6 y1=12 x2=34 y2=28 /><line x1=6 y1=28 x2=34 y2=12 /></g></svg>"}<div style="flex:1;height:1.2mm;background:#E5CFAE"></div></div>'
    telo = f'''{POZ()}{N.sneg(70, 70, blok=[(50, 320, 750, 1430)])}{N.planine(H, 140, seed=17)}
{N.logo(190, 28, 420)}
<div class="abs" style="left:50mm;top:330mm;width:700mm;height:1090mm;border-radius:26mm;{ram};box-shadow:0 10mm 24mm rgba(60,30,8,.3)"></div>
<div class="abs" style="left:80mm;top:360mm;width:640mm;height:1030mm;border-radius:16mm;background:linear-gradient(180deg,#FFFBF5,#FBF1E2);box-shadow:inset 0 2mm 6mm rgba(60,30,8,.25)"></div>
{N.snezna_kapa(40, 300, 720, 50, 21)}
{strelica_vodeni_zig(320, 590, 160, 700, "#C78D49", .1)}
<div class="abs" style="left:120mm;top:395mm;width:560mm">{naslov("#8B5017", 130, font="T", sub="Salaš Ekspres · Kopaonik", sub_boja="#1C5389")}</div>
<div class="abs" style="left:120mm;top:600mm;width:560mm">{meni("#4A2709", "#1C5389", "#E5CFAE", "", vel=48, razmak=11, kv_boja="#8B5017", sep_html=sep, visina=680)}</div>
{sevroni(365, 1300, 3, 70, "#C78D49", .3, .8)}'''
    strana("4_drvo_i_sneg", telo)

# ================================================================== 5 TRAKE SA STRELICAMA IZMEĐU (svaka grupa svoja traka)
def trake():
    css = """.g{background:#fff;border-radius:26mm;padding:16mm 36mm;box-shadow:0 0 0 2.4mm #D3E7F9,0 6mm 16mm rgba(28,83,137,.14)}"""
    grupe = ""
    for i, sek in enumerate(SEK):
        if i: grupe += f'<div class="cx" style="height:50mm">{sevroni_inline("#63A3E0")}</div>'
        stari = SEK[:]; N_ = None
        grupe += f'<div class="g">{meni_grupa(sek)}</div>'
    telo = f'''{POZ()}{N.sneg(81, 80, blok=[(60, 320, 740, 1440)])}{N.planine(H, 140, seed=19)}
{N.logo(190, 28, 420)}
<div class="abs" style="left:80mm;top:330mm;width:640mm">{naslov("#1C5389", 140, font="T", senka="#fff", sub="Salaš Ekspres · Kopaonik", sub_boja="#8B5017")}</div>
<div class="abs" style="left:70mm;top:545mm;width:660mm">{grupe}</div>'''
    strana("5_trake", telo, css)

def sevroni_inline(boja):
    return (f'<svg viewBox="0 0 100 60" style="width:44mm;height:26mm;opacity:.75"><polyline points="12,8 50,30 88,8" fill="none" stroke="{boja}" stroke-width="11" stroke-linecap="round" stroke-linejoin="round" opacity=".45"/>'
            f'<polyline points="12,30 50,52 88,30" fill="none" stroke="{boja}" stroke-width="11" stroke-linecap="round" stroke-linejoin="round"/></svg>')

def meni_grupa(sek):
    global SEK
    stari = SEK; SEK = [sek]
    try: return meni("#1C3550", "#1C5389", "#A9CBEE", "", vel=46, razmak=10, kv_boja="#63A3E0")
    finally: SEK = stari

# ================================================================== 6 VELIKI NASLOV (naslov preko cele širine, meni ispod)
def veliki_naslov():
    telo = f'''{POZ()}{N.sneg(93, 70, blok=[(50, 250, 750, 1440)])}{N.planine(H, 150, seed=23)}
{N.logo(225, 26, 350)}
<div class="abs" style="left:40mm;top:262mm;width:720mm;text-align:center">
 <div class="O" style="font-weight:700;line-height:.86"><span class="fit" style="font-size:100mm;color:#1C5389">All you</span></div>
 <div class="O" style="font-weight:700;line-height:.86"><span class="fit" style="font-size:100mm;color:#63A3E0">can eat</span></div></div>
<div class="abs" style="left:70mm;top:760mm;width:660mm;height:660mm;background:rgba(255,255,255,.94);border-radius:32mm;box-shadow:0 0 0 2.4mm #A9CBEE"></div>
{strelica_linija(400, 640, 120, "#63A3E0", 5, tacke=False)}
<div class="abs" style="left:110mm;top:790mm;width:580mm">{meni("#1C3550", "#8B5017", "#A9CBEE", "#D3E7F9", vel=42, razmak=9, kv_boja="#63A3E0", visina=600)}</div>'''
    strana("6_veliki_naslov", telo)

if __name__ == "__main__":
    for f in IZVOZ.glob("*"): f.unlink()
    for fn in (bela_kartica, staza_stil, plava_tabla, drvo, trake, veliki_naslov): fn()
