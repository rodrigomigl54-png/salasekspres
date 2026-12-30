#!/usr/bin/env python3
"""Nalepnice-putokazi do restorana Salaš Ekspres.

Pokretanje (iz ovog foldera):  python3 napravi.py && node render.js && python3 proba.py
Svaki stil ima dve nalepnice:
  desno: za stakleni ulaz (strelica desno), 600 x 300 mm (traka 1000 x 180 mm)
  dole:  za drvena vrata kod stepenica (strelica dole), 500 x 700 mm (traka 260 x 800 mm)
"""
import pathlib, random, re

OVDE = pathlib.Path(__file__).resolve().parent
KOREN = OVDE.parent.parent
IZVOZ = OVDE / "izvoz"; IZVOZ.mkdir(exist_ok=True)
FONT = (KOREN / "public/assets/fonts").as_uri()
FONT2 = (KOREN / "reklame/153x80/fontovi").as_uri()
IMGD = KOREN / "public/assets/img"
SVG_T = (IMGD / "salas_t.svg").read_text(encoding="utf-8")
SVG_W = (IMGD / "salas_w.svg").read_text(encoding="utf-8")

def logo_svg(varijanta="t", w=200, boja=None):
    s = SVG_T if varijanta == "t" else SVG_W
    s = re.sub(r"<\?xml[^>]*>", "", s)
    if boja:  # jednobojni logo (npr. beli za staklo)
        s = re.sub(r'fill="#[0-9A-Fa-f]{3,6}"', f'fill="{boja}"', s)
        s = re.sub(r"fill:#[0-9A-Fa-f]{3,6}", f"fill:{boja}", s)
    return s.replace("<svg", f'<svg style="width:{w}mm;height:{w*765/1190:.1f}mm;display:block"', 1)

TXT = {
    "desno": ("Ovuda do restorana", "Restaurant this way · Restaurant pe aici"),
    "dole": ("Restoran je dole", "Downstairs · Coborâți pe scări"),
}

CSS = """
@font-face{font-family:M;font-weight:500;src:url(@F/montserrat-latin-500-normal.woff2)}
@font-face{font-family:M;font-weight:500;src:url(@F/montserrat-latin-ext-500-normal.woff2);unicode-range:U+0100-024F}
@font-face{font-family:M;font-weight:700;src:url(@F/montserrat-latin-700-normal.woff2)}
@font-face{font-family:M;font-weight:700;src:url(@F/montserrat-latin-ext-700-normal.woff2);unicode-range:U+0100-024F}
@font-face{font-family:M;font-weight:800;src:url(@F/montserrat-latin-800-normal.woff2)}
@font-face{font-family:M;font-weight:800;src:url(@F/montserrat-latin-ext-800-normal.woff2);unicode-range:U+0100-024F}
@font-face{font-family:T;src:url(@F/titan-one-latin-400-normal.woff2)}
@font-face{font-family:O;font-weight:600;src:url(@G/oswald-latin-600-normal.woff2)}
@font-face{font-family:O;font-weight:600;src:url(@G/oswald-latin-ext-600-normal.woff2);unicode-range:U+0100-024F}
@font-face{font-family:O;font-weight:700;src:url(@G/oswald-latin-700-normal.woff2)}
@font-face{font-family:O;font-weight:700;src:url(@G/oswald-latin-ext-700-normal.woff2);unicode-range:U+0100-024F}
*{margin:0;padding:0;box-sizing:border-box}
body{position:relative;overflow:hidden;font-family:M,sans-serif;-webkit-print-color-adjust:exact;print-color-adjust:exact;background:transparent}
.abs{position:absolute}
.fx{display:flex;align-items:center;justify-content:center}
.col{display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center}
.sr{font-family:O;font-weight:700;text-transform:uppercase;line-height:1.02}
.ot{font-weight:700;letter-spacing:.04em}
""".replace("@F", FONT).replace("@G", FONT2)

def strana(ime, w, h, telo, css=""):
    s = (f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>{CSS}'
         f'@page{{size:{w}mm {h}mm;margin:0}}html,body{{width:{w}mm;height:{h}mm}}{css}</style></head><body>{telo}</body></html>')
    (IZVOZ / f"{ime}.html").write_text(s, encoding="utf-8")
    print("napravljeno:", ime, f"{w}x{h} mm")

def strelica(smer, vel, boja, debljina=None):
    rot = 0 if smer == "desno" else 90
    return (f'<svg viewBox="0 0 100 100" style="width:{vel}mm;height:{vel}mm;display:block;transform:rotate({rot}deg)">'
            f'<path d="M8,38 H54 V16 L94,50 L54,84 V62 H8 Z" fill="{boja}" stroke="{boja}" stroke-width="5" stroke-linejoin="round"/></svg>')

def ševroni(smer, n, vel, boja):
    out = ""
    for i in range(n):
        op = 0.35 + 0.65 * (i + 1) / n
        if smer == "desno":
            out += (f'<svg viewBox="0 0 60 100" style="width:{vel*.6}mm;height:{vel}mm;display:block;opacity:{op:.2f}">'
                    f'<polyline points="10,10 50,50 10,90" fill="none" stroke="{boja}" stroke-width="16" stroke-linecap="round" stroke-linejoin="round"/></svg>')
        else:
            out += (f'<svg viewBox="0 0 100 60" style="width:{vel}mm;height:{vel*.6}mm;display:block;opacity:{op:.2f}">'
                    f'<polyline points="10,10 50,50 90,10" fill="none" stroke="{boja}" stroke-width="16" stroke-linecap="round" stroke-linejoin="round"/></svg>')
    smr = "row" if smer == "desno" else "column"
    return f'<div style="display:flex;flex-direction:{smr};align-items:center;gap:{vel*.08}mm">{out}</div>'

def pahulje(w, h, n, seed, boja="#fff", op=.9, smin=5, smax=14, blok=()):
    r = random.Random(seed); out = ""; mesta = []
    for _ in range(4000):
        if len(mesta) >= n: break
        x, y, s = r.uniform(4, w - 4), r.uniform(4, h - 4), r.uniform(smin, smax)
        if any(a < x < c and b < y < d for a, b, c, d in blok): continue
        if any((x - px) ** 2 + (y - py) ** 2 < (s + ps + 8) ** 2 for px, py, ps in mesta): continue
        mesta.append((x, y, s)); k = ""
        for i in range(6):
            a = r.uniform(0, 60) + i * 60
            k += (f'<g transform="rotate({a:.0f} {x:.1f} {y:.1f})"><line x1="{x:.1f}" y1="{y:.1f}" x2="{x:.1f}" y2="{y-s:.1f}"/>'
                  f'<polyline points="{x-s*.28:.1f},{y-s*.78:.1f} {x:.1f},{y-s*.55:.1f} {x+s*.28:.1f},{y-s*.78:.1f}" fill="none"/></g>')
        out += f'<g stroke="{boja}" stroke-width="{s*.13:.2f}" stroke-linecap="round" opacity="{op}">{k}</g>'
    return f'<svg class="abs" style="left:0;top:0" width="{w}mm" height="{h}mm" viewBox="0 0 {w} {h}">{out}</svg>'

# ============================================================ 1 KLASIK (bela kartica, plava strelica)
def klasik(smer):
    sr, ost = TXT[smer]
    css = """.k{position:absolute;inset:0;background:#fff;border-radius:22mm;border:3mm solid #1C5389;box-shadow:inset 0 0 0 5mm #fff,inset 0 0 0 6.2mm #A9CBEE}
.kr{border-radius:50%;background:#1C5389;box-shadow:0 0 0 4mm #fff,0 0 0 6mm #63A3E0}"""
    if smer == "desno":
        w, h = 600, 300
        telo = f'''<div class="k"></div>
<div class="abs fx" style="left:20mm;top:0;width:290mm;height:300mm">{logo_svg("t", 255)}</div>
<div class="abs" style="left:318mm;top:45mm;width:2mm;height:210mm;background:#D9E8F7"></div>
<div class="abs col" style="left:330mm;top:0;width:250mm;height:300mm">
 <div class="kr fx" style="width:122mm;height:122mm">{strelica("desno", 86, "#fff")}</div>
 <div class="sr" style="font-size:27mm;color:#1C5389;margin-top:14mm">{sr}</div>
 <div class="ot" style="font-size:10mm;color:#8B5017;margin-top:4mm">{ost}</div></div>'''
    else:
        w, h = 500, 700
        telo = f'''<div class="k"></div>
<div class="abs fx" style="left:0;top:40mm;width:500mm">{logo_svg("t", 390)}</div>
<div class="abs" style="left:90mm;top:318mm;width:320mm;height:2mm;background:#D9E8F7"></div>
<div class="abs col" style="left:0;top:340mm;width:500mm">
 <div class="sr" style="font-size:44mm;color:#1C5389">{sr}</div>
 <div class="ot" style="font-size:13mm;color:#8B5017;margin-top:5mm">{ost}</div>
 <div class="kr fx" style="width:190mm;height:190mm;margin-top:26mm">{strelica("dole", 136, "#fff")}</div></div>'''
    strana(f"1_klasik_{smer}", w, h, telo, css)

# ============================================================ 2 STRELICA (cela nalepnica u obliku strelice)
def oblik_strelica(smer):
    sr, ost = TXT[smer]
    if smer == "desno":
        w, h = 640, 300
        put = "M22,22 H452 Q462,22 470,14 L632,150 L470,286 Q462,278 452,278 H22 Q4,278 4,260 V40 Q4,22 22,22 Z"
        sadr = f'''<div class="abs fx" style="left:30mm;top:22mm;width:230mm;height:256mm">{logo_svg("w", 205)}</div>
<div class="abs" style="left:262mm;top:70mm;width:1.6mm;height:160mm;background:rgba(255,255,255,.35)"></div>
<div class="abs col" style="left:270mm;top:22mm;width:210mm;height:256mm;align-items:flex-start;text-align:left">
 <div class="sr" style="font-size:38mm;color:#fff">Ovuda do<br>restorana</div>
 <div class="ot" style="font-size:9.5mm;color:#F1D29F;margin-top:6mm">Restaurant this way<br>Restaurant pe aici</div></div>'''
    else:
        w, h = 500, 720
        put = "M40,4 H460 Q496,4 496,40 V470 Q496,480 506,488 L250,716 L-6,488 Q4,480 4,470 V40 Q4,4 40,4 Z"
        put = "M40,4 H460 Q496,4 496,40 V468 Q496,478 488,484 L250,716 L12,484 Q4,478 4,468 V40 Q4,4 40,4 Z"
        sadr = f'''<div class="abs fx" style="left:0;top:40mm;width:500mm">{logo_svg("w", 380)}</div>
<div class="abs" style="left:100mm;top:318mm;width:300mm;height:1.6mm;background:rgba(255,255,255,.35)"></div>
<div class="abs col" style="left:0;top:340mm;width:500mm">
 <div class="sr" style="font-size:48mm;color:#fff">Restoran<br>je dole</div>
 <div class="ot" style="font-size:13mm;color:#F1D29F;margin-top:6mm">Downstairs · Coborâți pe scări</div></div>'''
    telo = (f'<svg class="abs" style="left:0;top:0" width="{w}mm" height="{h}mm" viewBox="0 0 {w} {h}">'
            f'<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#1F5E99"/><stop offset="1" stop-color="#143F6B"/></linearGradient></defs>'
            f'<path d="{put}" fill="url(#g)" stroke="#fff" stroke-width="5"/><path d="{put}" fill="none" stroke="#63A3E0" stroke-width="2" transform="translate(0,0)" opacity=".0"/></svg>'
            + sadr)
    strana(f"2_strelica_{smer}", w, h, telo)

# ============================================================ 3 MRAZ (samo belo, za staklo, kao planine na vratima)
def mraz(smer):
    sr, ost = TXT[smer]
    planina = ('<svg viewBox="0 0 400 60" style="width:{w}mm;height:{h}mm;display:block"><polyline points="0,55 60,40 110,48 170,12 205,30 240,20 300,44 345,36 400,52" '
               'fill="none" stroke="#fff" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"/></svg>')
    if smer == "desno":
        w, h = 600, 260
        telo = f'''<div class="abs fx" style="left:0;top:10mm;width:270mm;height:200mm">{logo_svg("w", 250, "#FFFFFF")}</div>
<div class="abs" style="left:300mm;top:52mm">{ševroni("desno", 3, 96, "#fff")}</div>
<div class="abs col" style="left:270mm;top:160mm;width:330mm">
 <div class="sr" style="font-size:26mm;color:#fff">{sr}</div><div class="ot" style="font-size:9mm;color:#fff;margin-top:3mm;opacity:.9">{ost}</div></div>
<div class="abs" style="left:0;top:214mm">{planina.format(w=600, h=46)}</div>'''
    else:
        w, h = 460, 700
        telo = f'''<div class="abs fx" style="left:0;top:20mm;width:460mm">{logo_svg("w", 360, "#FFFFFF")}</div>
<div class="abs col" style="left:0;top:282mm;width:460mm">
 <div class="sr" style="font-size:42mm;color:#fff">{sr}</div><div class="ot" style="font-size:12mm;color:#fff;margin-top:4mm;opacity:.9">{ost}</div></div>
<div class="abs fx" style="left:0;top:420mm;width:460mm">{ševroni("dole", 3, 110, "#fff")}</div>
<div class="abs" style="left:0;top:640mm">{planina.format(w=460, h=56)}</div>'''
    strana(f"3_mraz_staklo_{smer}", w, h, telo)

# ============================================================ 4 DRVENI PUTOKAZ
DRVO = ("background:repeating-linear-gradient(@A,rgba(0,0,0,.0) 0 7mm,rgba(60,30,8,.13) 7mm 8mm,rgba(0,0,0,0) 8mm 15mm,rgba(255,220,170,.07) 15mm 17mm),"
        "linear-gradient(@B,#A8661F 0%,#8B5017 55%,#6E3D10 100%)")
def drvo(smer):
    sr, ost = TXT[smer]
    kapa = lambda w: (f'<svg viewBox="0 0 200 24" preserveAspectRatio="none" style="position:absolute;left:-2mm;top:-9mm;width:{w}mm;height:30mm;filter:drop-shadow(0 1.5mm 1mm rgba(0,0,0,.3))">'
                      '<path d="M0,20 C10,6 22,4 32,12 C42,2 58,2 66,11 C78,1 92,4 100,12 C110,2 126,3 134,11 C146,0 162,4 170,12 C180,4 194,6 200,18 L200,24 L0,24 Z" fill="#fff"/></svg>')
    if smer == "desno":
        w, h = 640, 270
        klip = "polygon(0 6%,84% 6%,100% 53%,84% 100%,0 100%)"
        telo = f'''<div class="abs" style="left:0;top:0;width:{w}mm;height:{h}mm;clip-path:{klip};{DRVO.replace("@A","180deg").replace("@B","180deg")}"></div>
<div class="abs" style="left:0;top:16mm;width:{w*.84+4:.0f}mm;height:0">{kapa(w*.84+6)}</div>
<div class="abs" style="left:14mm;top:30mm;width:6mm;height:6mm;border-radius:50%;background:#3E2208;box-shadow:0 216mm 0 #3E2208"></div>
<div class="abs fx" style="left:24mm;top:16mm;width:250mm;height:254mm">{logo_svg("w", 230)}</div>
<div class="abs col" style="left:280mm;top:16mm;width:250mm;height:254mm;align-items:flex-start;text-align:left">
 <div style="font-family:T;font-size:34mm;line-height:1.05;color:#FBF4EA;text-shadow:0 1.5mm 0 #4A2709">Ovuda do<br>restorana</div>
 <div class="ot" style="font-size:9.5mm;color:#F1D29F;margin-top:6mm">Restaurant this way<br>Restaurant pe aici</div></div>'''
    else:
        w, h = 470, 740
        klip = "polygon(0 3%,100% 3%,100% 80%,50% 100%,0 80%)"
        telo = f'''<div class="abs" style="left:0;top:0;width:{w}mm;height:{h}mm;clip-path:{klip};{DRVO.replace("@A","90deg").replace("@B","90deg")}"></div>
<div class="abs" style="left:0;top:22mm;width:{w}mm;height:0">{kapa(w+4)}</div>
<div class="abs fx" style="left:0;top:58mm;width:{w}mm">{logo_svg("w", 370)}</div>
<div class="abs col" style="left:0;top:330mm;width:{w}mm">
 <div style="font-family:T;font-size:46mm;line-height:1.05;color:#FBF4EA;text-shadow:0 1.6mm 0 #4A2709">Restoran<br>je dole</div>
 <div class="ot" style="font-size:12mm;color:#F1D29F;margin-top:6mm">Downstairs · Coborâți pe scări</div>
 <div style="margin-top:12mm">{strelica("dole", 92, "#FBF4EA")}</div></div>'''
    strana(f"4_drveni_putokaz_{smer}", w, h, telo)

# ============================================================ 5 ZNAK (plavi okrugli znak + tabla sa logom)
def znak(smer):
    sr, ost = TXT[smer]
    disk = lambda d: (f'<div class="fx" style="width:{d}mm;height:{d}mm;border-radius:50%;background:#1C5389;'
                      f'box-shadow:0 0 0 {d*.045:.1f}mm #fff,0 0 0 {d*.06:.1f}mm #1C5389">{strelica(smer, d*.68, "#fff")}</div>')
    tabla = "background:#fff;border-radius:14mm;border:2.6mm solid #1C5389"
    if smer == "desno":
        w, h = 650, 300
        telo = f'''<div class="abs col" style="left:8mm;top:20mm;width:352mm;height:260mm;{tabla}">
 {logo_svg("t", 250)}<div class="sr" style="font-size:20mm;color:#1C5389;margin-top:7mm">{sr}</div>
 <div class="ot" style="font-size:7.8mm;color:#8B5017;margin-top:2mm">{ost}</div></div>
<div class="abs" style="left:392mm;top:32mm">{disk(236)}</div>'''
    else:
        w, h = 480, 720
        telo = f'''<div class="abs col" style="left:8mm;top:8mm;width:464mm;height:400mm;{tabla}">
 {logo_svg("t", 340)}<div class="sr" style="font-size:36mm;color:#1C5389;margin-top:10mm">{sr}</div>
 <div class="ot" style="font-size:11.5mm;color:#8B5017;margin-top:3mm">{ost}</div></div>
<div class="abs" style="left:{(w-268)/2}mm;top:436mm">{disk(268)}</div>'''
    strana(f"5_znak_{smer}", w, h, telo)

# ============================================================ 6 STOPE U SNEGU
def stopa(x, y, rot, s, boja):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})" fill="{boja}">'
            f'<ellipse cx="0" cy="-7" rx="5.6" ry="8.4"/><ellipse cx="0" cy="9" rx="4.4" ry="4.6"/></g>')
def stope(smer):
    sr, ost = TXT[smer]
    css = """.p{position:absolute;inset:0;border-radius:24mm;overflow:hidden;background:linear-gradient(180deg,#EEF6FE 0%,#D3E7F9 100%);border:3mm solid #fff;box-shadow:inset 0 0 0 1.2mm #A9CBEE}"""
    if smer == "desno":
        w, h = 600, 300
        tr = ""
        for i in range(7):
            x = 40 + i * 52; y = 238 + (-9 if i % 2 else 9)
            tr += stopa(x, y, 90, 1.45 + i * .06, "#8B5017" if i % 2 else "#A8662A")
        telo = f'''<div class="p">{pahulje(w, h, 26, 3, blok=[(20, 20, 580, 280)])}</div>
<div class="abs fx" style="left:20mm;top:12mm;width:300mm;height:200mm">{logo_svg("t", 270)}</div>
<div class="abs col" style="left:322mm;top:20mm;width:250mm;height:190mm">
 <div class="sr" style="font-size:30mm;color:#1C5389">{sr}</div><div class="ot" style="font-size:9.5mm;color:#8B5017;margin-top:4mm">{ost}</div></div>
<svg class="abs" style="left:0;top:0" width="{w}mm" height="{h}mm" viewBox="0 0 {w} {h}">{tr}</svg>
<div class="abs" style="left:440mm;top:194mm">{strelica("desno", 96, "#1C5389")}</div>'''
    else:
        w, h = 500, 700
        tr = ""
        stepenik = ""
        for i in range(5):
            y0 = 440 + i * 44; x0 = 90 + i * 64
            stepenik += f'<path d="M{x0-40},{y0} H{x0+40} V{y0+44}" fill="none" stroke="#A9CBEE" stroke-width="5" stroke-linecap="round"/>'
            tr += stopa(x0 - 14 + (8 if i % 2 else -8), y0 - 12, 155, 1.3, "#8B5017" if i % 2 else "#A8662A")
        telo = f'''<div class="p">{pahulje(w, h, 30, 7, blok=[(20, 20, 480, 680)])}</div>
<div class="abs fx" style="left:0;top:32mm;width:500mm">{logo_svg("t", 380)}</div>
<div class="abs col" style="left:0;top:300mm;width:500mm">
 <div class="sr" style="font-size:44mm;color:#1C5389">{sr}</div><div class="ot" style="font-size:12.5mm;color:#8B5017;margin-top:4mm">{ost}</div></div>
<svg class="abs" style="left:0;top:0" width="{w}mm" height="{h}mm" viewBox="0 0 {w} {h}">{stepenik}{tr}</svg>
<div class="abs" style="left:380mm;top:560mm">{strelica("dole", 100, "#1C5389")}</div>'''
    strana(f"6_stope_u_snegu_{smer}", w, h, telo, css)

# ============================================================ 7 TRAKA (dugačka traka sa ševronima)
def traka(smer):
    css = ".t{position:absolute;inset:0;border-radius:14mm;background:linear-gradient(90deg,#143F6B,#1C5389 50%,#143F6B);border:2.4mm solid #fff;box-shadow:inset 0 0 0 4mm #1C5389,inset 0 0 0 5.2mm #63A3E0}"
    if smer == "desno":
        w, h = 1000, 180
        telo = f'''<div class="t"></div>
<div class="abs" style="left:34mm;top:36mm">{ševroni("desno", 4, 108, "#F1D29F")}</div>
<div class="abs col" style="left:250mm;top:0;width:500mm;height:180mm;flex-direction:row;gap:16mm">
 {logo_svg("w", 200)}<div style="text-align:left"><div class="sr" style="font-size:30mm;color:#fff">Ovuda do<br>restorana</div>
 <div class="ot" style="font-size:8mm;color:#F1D29F;margin-top:3mm">Restaurant this way · pe aici</div></div></div>
<div class="abs" style="right:34mm;top:36mm">{ševroni("desno", 4, 108, "#F1D29F")}</div>'''
    else:
        w, h = 260, 800
        telo = f'''<div class="t" style="background:linear-gradient(180deg,#143F6B,#1C5389 50%,#143F6B)"></div>
<div class="abs fx" style="left:0;top:30mm;width:260mm">{logo_svg("w", 210)}</div>
<div class="abs col" style="left:0;top:190mm;width:260mm">
 <div class="sr" style="font-size:36mm;color:#fff">Restoran<br>je dole</div>
 <div class="ot" style="font-size:8.5mm;color:#F1D29F;margin-top:4mm">Downstairs<br>Coborâți pe scări</div></div>
<div class="abs fx" style="left:0;top:400mm;width:260mm">{ševroni("dole", 4, 110, "#F1D29F")}</div>'''
    strana(f"7_traka_{smer}", w, h, telo, css)

if __name__ == "__main__":
    for f in IZVOZ.glob("*"): f.unlink()
    for fn in (klasik, oblik_strelica, mraz, drvo, znak, stope, traka):
        fn("desno"); fn("dole")
