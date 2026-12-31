#!/usr/bin/env python3
"""Reklama Salaš Ekspres, 153 x 80 cm (1530 x 800 mm), više tema i verzija.

Pokretanje:  python3 napravi.py && node render.js
HTML ide u izvoz/, render.js od njega pravi PDF za štampu (1530 x 800 mm),
JPG u punoj rezoluciji (150 dpi, 9036 x 4724 px) i mali JPG za pregled.
Fotografije: foto/ (izvori u foto/IZVORI.txt).
"""
import pathlib, random, math

OVDE = pathlib.Path(__file__).resolve().parent
KOREN = OVDE.parent.parent
IZVOZ = OVDE / "izvoz"; IZVOZ.mkdir(exist_ok=True)
FONT = (KOREN / "public/assets/fonts").as_uri()
FONT2 = (OVDE / "fontovi").as_uri()
IMG = (KOREN / "public/assets/img").as_uri()
W, H = 1530, 800
LOGO_T, LOGO_W = f"{IMG}/salas_t.svg", f"{IMG}/salas_w.svg"
LOGO_ODNOS = 765 / 1190  # visina / širina

# ------------------------------------------------------------------ sadržaj (cene konačne)
FOTO = {
    "dorucak": ("u_dorucak", "50% 50%"),
    "rucak": ("u_rucak", "35% 60%"),
    "vecera": ("u_vecera2", "50% 40%"),
    "pile": ("u_pile", "45% 50%"),
    "burger": ("u_burger", "50% 60%"),
    "pinsa": ("u_pinsa", "55% 55%"),
    "pansion": ("u_pansion", "50% 60%"),
    "rebra": ("u_vecera", "40% 50%"),
}
def foto(k):
    ime, poz = FOTO[k]
    return (OVDE / "foto" / f"{ime}.jpg").as_uri(), poz

# ključ: (naziv, podnaslov, cena u din ili None)
ST = {
    "dorucak": ("Doručak", "Švedski sto", "850"),
    "rucak": ("Ručak", "Švedski sto", "1.800"),
    "vecera": ("Večera", "Švedski sto", "1.800"),
    "pile": ("Grill pile", "", "3.500"),
    "burger": ("Burger", "Foot OG", None),
    "pinsa": ("Pinsa bar", "", None),
}
SEST = ["dorucak", "rucak", "vecera", "pile", "burger", "pinsa"]
PANS = [("Pansion", "doručak · ručak · večera", "35"), ("Polupansion", "doručak · večera", "24")]

# ------------------------------------------------------------------ CSS
CSS = """
@font-face{font-family:M;font-weight:500;src:url(@F/montserrat-latin-500-normal.woff2)}
@font-face{font-family:M;font-weight:500;src:url(@F/montserrat-latin-ext-500-normal.woff2);unicode-range:U+0100-024F}
@font-face{font-family:M;font-weight:700;src:url(@F/montserrat-latin-700-normal.woff2)}
@font-face{font-family:M;font-weight:700;src:url(@F/montserrat-latin-ext-700-normal.woff2);unicode-range:U+0100-024F}
@font-face{font-family:M;font-weight:800;src:url(@F/montserrat-latin-800-normal.woff2)}
@font-face{font-family:M;font-weight:800;src:url(@F/montserrat-latin-ext-800-normal.woff2);unicode-range:U+0100-024F}
@font-face{font-family:T;src:url(@F/titan-one-latin-400-normal.woff2)}
@font-face{font-family:O;font-weight:500;src:url(@G/oswald-latin-500-normal.woff2)}
@font-face{font-family:O;font-weight:500;src:url(@G/oswald-latin-ext-500-normal.woff2);unicode-range:U+0100-024F}
@font-face{font-family:O;font-weight:600;src:url(@G/oswald-latin-600-normal.woff2)}
@font-face{font-family:O;font-weight:600;src:url(@G/oswald-latin-ext-600-normal.woff2);unicode-range:U+0100-024F}
@font-face{font-family:O;font-weight:700;src:url(@G/oswald-latin-700-normal.woff2)}
@font-face{font-family:O;font-weight:700;src:url(@G/oswald-latin-ext-700-normal.woff2);unicode-range:U+0100-024F}
@page{size:1530mm 800mm;margin:0}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1530mm;height:800mm;overflow:hidden}
body{font-family:M,sans-serif;color:#1C5389;position:relative;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.abs{position:absolute}
.ph{background-size:cover;background-repeat:no-repeat}
.v{font-size:.42em;font-weight:600;margin-left:.12em;letter-spacing:0}
.o{font-family:O;text-transform:uppercase}
.nebo{position:absolute;inset:0;background:linear-gradient(180deg,#EEF6FE 0%,#D3E7F9 100%)}
.noc{position:absolute;inset:0;background:radial-gradient(120% 90% at 30% 20%,#1A3C61 0%,#132F4E 45%,#0E2236 100%)}
.krem{position:absolute;inset:0;background:linear-gradient(180deg,#FFFBF5 0%,#F6EAD8 100%)}
""".replace("@F", FONT).replace("@G", FONT2)

def strana(ime, telo, css=""):
    s = f'<!DOCTYPE html><html lang="sr"><head><meta charset="utf-8"><style>{CSS}{css}</style></head><body>{telo}</body></html>'
    (IZVOZ / f"{ime}.html").write_text(s, encoding="utf-8")
    print("napravljeno:", ime)

def din(c): return f'{c}<span class="v">din</span>'
def eur(c): return f'{c}<span class="v">€</span>'
def logo(x, y, w, tamni=False, extra=""):
    return f'<img class="abs" src="{LOGO_W if tamni else LOGO_T}" style="left:{x}mm;top:{y}mm;width:{w}mm;{extra}">'

# ------------------------------------------------------------------ sneg i planine (tema sa flajera)
def pahulja(x, y, s, rot, op, boja):
    k = ""
    for i in range(6):
        a = rot + i * 60
        k += (f'<g transform="rotate({a:.1f} {x:.1f} {y:.1f})"><line x1="{x:.1f}" y1="{y:.1f}" x2="{x:.1f}" y2="{y-s:.1f}"/>'
              f'<polyline points="{x-s*.28:.1f},{y-s*.78:.1f} {x:.1f},{y-s*.55:.1f} {x+s*.28:.1f},{y-s*.78:.1f}" fill="none"/></g>')
    return f'<g stroke="{boja}" stroke-width="{s*0.13:.2f}" stroke-linecap="round" opacity="{op:.2f}" filter="url(#sh)">{k}</g>'

def sneg(seed, n, blok=(), boja="#FFFFFF", senka="#6E9FD0", smin=8, smax=24):
    r = random.Random(seed); out = ""; mesta = []; pok = 0
    while len(mesta) < n and pok < 30000:
        pok += 1
        x, y = r.uniform(4, W - 4), r.uniform(4, H - 4)
        s = r.choice([smin * .6, smin, (smin + smax) / 2, smax * .8, smax])
        if any(a - s < x < c + s and b - s < y < d + s for a, b, c, d in blok): continue
        if any((x - px) ** 2 + (y - py) ** 2 < (s + ps + 20) ** 2 for px, py, ps in mesta): continue
        mesta.append((x, y, s))
        if s < smin: out += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{s*.35:.1f}" fill="{boja}" opacity=".9" filter="url(#sh)"/>'
        else: out += pahulja(x, y, s, r.uniform(0, 60), r.uniform(.7, .95), boja)
    return (f'<svg class="abs" style="left:0;top:0" width="{W}mm" height="{H}mm" viewBox="0 0 {W} {H}">'
            f'<defs><filter id="sh" x="-50%" y="-50%" width="200%" height="200%"><feDropShadow dx="0" dy="1.2" stdDeviation="1.6" flood-color="{senka}" flood-opacity=".55"/></filter></defs>{out}</svg>')

def planine(boje=("#C3DCF3", "#A9CBEE", "#E9F3FD"), visina=1.0, kape=None):
    out = ""
    for (seed, base, amp, n), col in zip([(3, 690, 150, 9), (7, 740, 120, 12), (11, 790, 60, 8)], boje):
        r = random.Random(seed); pts = []; x = -10
        while x < W + 20:
            pts.append((x, H - (H - base) * visina - (r.uniform(.2, 1) * amp if len(pts) % 2 == 0 else r.uniform(0, .35) * amp) * visina))
            x += r.uniform(W / n * .6, W / n * 1.4)
        d = f"M-10,{H+10} " + " ".join(f"L{a:.1f},{b:.1f}" for a, b in pts) + f" L{W+20},{H+10} Z"
        out += f'<path d="{d}" fill="{col}"/>'
    return f'<svg class="abs" style="left:0;top:0" width="{W}mm" height="{H}mm" viewBox="0 0 {W} {H}">{out}</svg>'

# ================================================================== 1+2  EKRANI (kao table u restoranu)
EKRAN_CSS = """
.ek{border-radius:9mm;overflow:hidden;border:5mm solid var(--okvir);box-shadow:0 10mm 26mm rgba(14,34,54,.35)}
.ek .ph{position:absolute;inset:0}
.tr{position:absolute;left:0;right:0;display:flex;align-items:center;justify-content:space-between;padding:0 14mm;gap:5mm;
 background:var(--traka);box-shadow:0 2mm 8mm rgba(0,0,0,.18)}
.tr .n{font-family:O;font-weight:700;text-transform:uppercase;color:var(--ime);line-height:.98;font-size:34mm;white-space:nowrap}
.tr .n small{display:block;font-weight:500;font-size:22mm;color:var(--pod);margin-top:2mm}
.tr .c{font-family:O;font-weight:600;font-size:52mm;line-height:1;color:var(--cena);white-space:nowrap}
.tr.sam{justify-content:center}.tr.sam .n{font-size:50mm;text-align:center}
.pk{border-radius:12mm;padding:16mm 20mm;background:var(--pk);box-shadow:0 8mm 22mm rgba(14,34,54,.25)}
.pk .pt{font-weight:800;font-size:13mm;letter-spacing:.2em;color:var(--pkt);margin-bottom:4mm}
.pr{display:flex;align-items:center;justify-content:space-between;padding:7mm 0;border-top:.8mm solid var(--pkl)}
.pr b{display:block;font-family:O;font-weight:700;text-transform:uppercase;font-size:34mm;line-height:1;color:var(--pki)}
.pr small{display:block;font-size:11mm;font-weight:500;color:var(--pkp);margin-top:2mm}
.pr em{font-style:normal;font-family:O;font-weight:600;font-size:56mm;line-height:1;color:var(--pkc)}
"""

def ekran(k, x, y, w, h, traka_y=None, traka_h=96):
    url, poz = foto(k); ime, pod, cena = ST[k]
    ty = traka_y if traka_y is not None else h - traka_h - 40
    if cena:
        st_ = ' style="font-size:29mm"' if len(ime) > 8 else ""
        sadr = f'<div class="n"{st_}>{ime}{f"<small>{pod}</small>" if pod else ""}</div><div class="c">{din(cena)}</div>'
        kl = "tr"
    else:
        sadr = f'<div class="n">{ime}</div>'; kl = "tr sam"
    return (f'<div class="abs ek" style="left:{x}mm;top:{y}mm;width:{w}mm;height:{h}mm">'
            f'<div class="ph" style="background-image:url({url});background-position:{poz}"></div>'
            f'<div class="{kl}" style="top:{ty}mm;height:{traka_h}mm">{sadr}</div></div>')

def pans_kartica(x, y, w):
    redovi = "".join(f'<div class="pr"><div><b>{a}</b><small>{b}</small></div><em>{eur(c)}</em></div>' for a, b, c in PANS)
    return f'<div class="abs pk" style="left:{x}mm;top:{y}mm;width:{w}mm"><div class="pt">MOGUĆNOST PANSIONA</div>{redovi}</div>'

def ekrani(tamna):
    x0, y0, gx, gy = 450, 36, 22, 22
    w = (W - 40 - x0 - 2 * gx) / 3; h = (H - 2 * y0 - gy) / 2
    ek = ""
    for i, k in enumerate(SEST):
        ek += ekran(k, x0 + (i % 3) * (w + gx), y0 + (i // 3) * (h + gy), w, h, traka_y=(h - 96 - 34))
    if tamna:
        boje = ("--okvir:#D9A85B;--traka:#FBF4EA;--ime:#0E2236;--pod:#8B5017;--cena:#8B5017;"
                "--pk:rgba(14,34,54,.85);--pkt:#D9A85B;--pkl:rgba(241,210,159,.3);--pki:#FBF4EA;--pkp:#AFC3D8;--pkc:#F1D29F")
        poz = (f'<div class="noc"></div><div class="abs ph" style="inset:0;background-image:url({IMG}/hero_noc.jpg);background-position:center 40%;opacity:.2"></div>'
               + sneg(21, 70, blok=[(440, 20, 1510, 780), (30, 20, 420, 780)], boja="#FBF4EA", senka="#000", smin=6, smax=16))
        tag = "color:#F1D29F"
    else:
        boje = ("--okvir:#1C5389;--traka:#FFFFFF;--ime:#1C5389;--pod:#63A3E0;--cena:#8B5017;"
                "--pk:#1C5389;--pkt:#A9D0F5;--pkl:rgba(169,208,245,.35);--pki:#FFFFFF;--pkp:#DCEBFA;--pkc:#FFFFFF")
        poz = '<div class="nebo"></div>' + planine(visina=.5) + sneg(5, 70, blok=[(440, 20, 1510, 780), (30, 20, 420, 780)])
        tag = "color:#8B5017"
    telo = f'''<div style="position:absolute;inset:0;{boje}">{poz}
{logo(30, 40, 400, tamni=tamna)}
<div class="abs o" style="left:30mm;top:318mm;width:400mm;text-align:center;font-weight:600;font-size:22mm;line-height:1.3;letter-spacing:.1em;{tag}">Švedski sto · Grill<br>Burger · Pinsa</div>
{pans_kartica(40, 445, 380)}
{ek}</div>'''
    strana("01_ekrani_dan" if not tamna else "02_ekrani_noc", telo, EKRAN_CSS)

# ================================================================== 3  ZID EKRANA (pun format)
def zid():
    hh = 168; g = 5
    w = (W - 5 * g) / 6
    kol = ""
    for i, k in enumerate(SEST):
        url, poz = foto(k); ime, pod, cena = ST[k]
        cen = f'<div class="c">{din(cena)}</div>' if cena else ""
        podn = pod or ("&nbsp;")
        kol += (f'<div class="abs kz" style="left:{i*(w+g):.1f}mm;top:{hh}mm;width:{w:.1f}mm;height:{H-hh}mm">'
                f'<div class="ph" style="position:absolute;inset:0;background-image:url({url});background-position:{poz}"></div>'
                f'<div class="lb"><div class="p">{podn}</div><div class="n">{ime}</div>{cen}</div></div>')
    pans = "".join(f'<div class="pp"><b>{a}</b><em>{eur(c)}</em><small>{b}</small></div>' for a, b, c in PANS)
    telo = f'''<div class="nebo"></div>{sneg(31, 40, blok=[(0, 160, W, H), (20, 0, 420, 168), (430, 20, 1510, 160)], smin=6, smax=16)}
<div class="abs" style="left:0;top:{hh}mm;width:{W}mm;height:{H-hh}mm;background:#0E2236"></div>
{logo(36, 12, 222)}
<div class="abs o" style="left:290mm;top:34mm;font-weight:700;font-size:50mm;line-height:1;color:#1C5389">Topla hrana na vrhu Kopaonika</div>
<div class="abs o" style="left:292mm;top:110mm;font-weight:500;font-size:21mm;letter-spacing:.18em;color:#8B5017">Švedski sto · Grill · Burger · Pinsa</div>
<div class="abs pps" style="right:30mm;top:16mm;width:420mm">{pans}</div>
{kol}'''
    css = """
.kz{overflow:hidden}
.kz .lb{position:absolute;left:0;right:0;bottom:34mm;background:#fff;padding:12mm 10mm 14mm;text-align:center;box-shadow:0 3mm 10mm rgba(0,0,0,.25)}
.kz .p{font-family:O;font-weight:500;text-transform:uppercase;font-size:15mm;letter-spacing:.14em;color:#63A3E0;line-height:1}
.kz .n{font-family:O;font-weight:700;text-transform:uppercase;font-size:44mm;line-height:1.05;color:#1C5389;margin-top:3mm;white-space:nowrap}
.kz .c{font-family:O;font-weight:600;font-size:52mm;line-height:1;color:#8B5017;margin-top:4mm}
.pps{display:flex;flex-direction:column;gap:8mm}
.pp{background:#1C5389;color:#fff;border-radius:12mm;padding:6mm 18mm;display:grid;grid-template-columns:1fr auto;column-gap:12mm;align-items:center;box-shadow:0 6mm 16mm rgba(28,83,137,.25)}
.pp b{font-family:O;font-weight:700;text-transform:uppercase;font-size:28mm;line-height:1}
.pp em{font-style:normal;font-family:O;font-weight:600;font-size:46mm;line-height:1;color:#F1D29F;text-align:right;grid-row:1/3;grid-column:2}
.pp small{grid-column:1;font-size:10.5mm;font-weight:500;color:#DCEBFA;margin-top:1mm}
"""
    strana("03_zid_ekrana", telo, css)

# ================================================================== 4+5  KRUGOVI, cena u centru kruga
KRUG_CSS = """
.kr{border-radius:50%;box-shadow:0 8mm 22mm rgba(14,34,54,.35)}
.kr .ph{position:absolute;inset:0;border-radius:50%}
.kr .pr1{position:absolute;inset:0;border-radius:50%;border:var(--b1) solid var(--r1)}
.kr .pr2{position:absolute;inset:var(--b1);border-radius:50%;border:2.2mm solid var(--r2)}
.kr .cd{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);border-radius:50%;background:var(--cd);display:flex;flex-direction:column;align-items:center;justify-content:center;
 box-shadow:0 4mm 14mm rgba(0,0,0,.45);border:2.4mm solid var(--cdb)}
.kr .cd b{font-family:O;font-weight:600;line-height:.95;color:var(--cdt);white-space:nowrap}
.kr .cd i{font-style:normal;font-family:O;font-weight:500;text-transform:uppercase;letter-spacing:.2em;color:var(--cdi);margin-top:1mm}
.rib{position:absolute;left:50%;transform:translateX(-50%);white-space:nowrap;text-align:center}
.rib span{display:inline-block;font-family:O;font-weight:700;text-transform:uppercase;color:var(--rt);background:var(--rb);padding:2mm 14mm 3mm;line-height:1.15;position:relative;box-shadow:0 3mm 8mm rgba(0,0,0,.25)}
.rib span:before,.rib span:after{content:"";position:absolute;top:5mm;width:12mm;height:100%;background:var(--rd);z-index:-1}
.rib span:before{left:-8mm;clip-path:polygon(0 0,100% 0,100% 100%,0 100%,40% 50%)}
.rib span:after{right:-8mm;clip-path:polygon(0 0,100% 0,60% 50%,100% 100%,0 100%)}
.rib small{display:block;font-family:O;font-weight:500;text-transform:uppercase;letter-spacing:.2em;color:var(--rs);margin-top:4mm}
.ptr{display:flex;align-items:center;justify-content:center;gap:28mm;border-radius:60mm;padding:10mm 40mm;background:var(--pb);box-shadow:0 8mm 22mm rgba(14,34,54,.25)}
.ptr div{display:flex;align-items:baseline;gap:9mm}
.ptr b{font-family:O;font-weight:700;text-transform:uppercase;font-size:34mm;color:var(--pt);line-height:1}
.ptr em{font-style:normal;font-family:O;font-weight:600;font-size:52mm;color:var(--pc);line-height:1}
.ptr small{font-size:11mm;font-weight:500;color:var(--ps)}
.ptr i{width:1mm;height:42mm;background:var(--pl)}
"""

def krug(k, cx, cy, d):
    url, poz = foto(k); ime, pod, cena = ST[k]; r = d / 2
    if cena:
        cd = d * .5; cen = f'<div class="cd" style="width:{cd}mm;height:{cd}mm"><b style="font-size:{d*.17:.1f}mm">{cena}</b><i style="font-size:{d*.055:.1f}mm">din</i></div>'
    else:
        cen = ""
    rib = (f'<div class="rib" style="top:{cy+r-14}mm;left:{cx}mm"><span style="font-size:{d*.135:.1f}mm">{ime}</span>'
           + (f'<small style="font-size:{d*.06:.1f}mm">{pod}</small>' if pod else "") + '</div>')
    return (f'<div class="abs kr" style="left:{cx-r}mm;top:{cy-r}mm;width:{d}mm;height:{d}mm">'
            f'<div class="ph" style="background-image:url({url});background-position:{poz}"></div><div class="pr1"></div><div class="pr2"></div>{cen}</div>{rib}')

def krugovi(tamna):
    d = 218; cy = 432; xs = [W / 2 + (i - 2.5) * 246 for i in range(6)]
    kr = "".join(krug(k, x, cy, d) for k, x in zip(SEST, xs))
    pans = '<i></i>'.join(f'<div><b>{a}</b><em>{eur(c)}</em><small>{b}</small></div>' for a, b, c in PANS)
    if tamna:
        boje = ("--b1:9mm;--r1:#D9A85B;--r2:#FBF4EA;--cd:#0E2236;--cdb:#D9A85B;--cdt:#F1D29F;--cdi:#FBF4EA;"
                "--rt:#0E2236;--rb:#F1D29F;--rd:#B8893F;--rs:#AFC3D8;--pb:rgba(251,244,234,.96);--pt:#0E2236;--pc:#8B5017;--ps:#5A6F86;--pl:#D9A85B")
        poz = ('<div class="noc"></div>' + planine(boje=("#163657", "#1B4069", "#10283F"), visina=.55)
               + sneg(41, 110, blok=[(20, 300, 1510, 640), (500, 10, 1030, 260), (250, 650, 1280, 790)], boja="#FBF4EA", senka="#000", smin=6, smax=18))
    else:
        boje = ("--b1:9mm;--r1:#FFFFFF;--r2:#1C5389;--cd:#1C5389;--cdb:#FFFFFF;--cdt:#FFFFFF;--cdi:#A9D0F5;"
                "--rt:#FFFFFF;--rb:#1C5389;--rd:#123D69;--rs:#8B5017;--pb:#FFFFFF;--pt:#1C5389;--pc:#8B5017;--ps:#4C77A3;--pl:#A9CBEE")
        poz = '<div class="nebo"></div>' + planine(visina=.55) + sneg(9, 110, blok=[(20, 300, 1510, 640), (500, 10, 1030, 260), (250, 650, 1280, 790)])
    lw = 380
    telo = f'''<div style="position:absolute;inset:0;{boje}">{poz}
{logo(W/2-lw/2, 22, lw, tamni=tamna)}
{kr}
<div class="abs" style="left:0;right:0;top:668mm;display:flex;justify-content:center"><div class="ptr">{pans}</div></div></div>'''
    strana("04_krugovi_dan" if not tamna else "05_krugovi_noc", telo, KRUG_CSS)

# ================================================================== 6  POLAROIDI
def polaroid():
    cx = [650, 990, 1330]; cy = [212, 578]; rot = [-4, 3, -2, 3.5, -3, 2.5]
    pw, ph_ = 300, 240
    out = ""
    for i, k in enumerate(SEST):
        url, poz = foto(k); ime, pod, cena = ST[k]
        x, y = cx[i % 3], cy[i // 3]
        st = (f'<div class="st" style="top:{ph_-92}mm"><b>{cena}</b><i>din</i></div>' if cena else "")
        out += (f'<div class="abs pol" style="left:{x-pw/2-14}mm;top:{y-ph_/2-14}mm;width:{pw+28}mm;transform:rotate({rot[i]}deg)">'
                f'<div class="tp"></div><div class="ph" style="height:{ph_}mm;background-image:url({url});background-position:{poz}"></div>'
                f'<div class="cap">{ime}{f"<small>{pod}</small>" if pod else ""}</div>{st}</div>')
    tiket = "".join(f'<div class="tk"><div><b>{a}</b><small>{b}</small></div><em>{eur(c)}</em></div>' for a, b, c in PANS)
    telo = f'''<div class="nebo"></div>{planine(visina=.4)}{sneg(13, 120, blok=[(470, 40, 1510, 790), (30, 30, 440, 760)])}
{logo(40, 36, 400)}
<div class="abs" style="left:40mm;top:316mm;width:400mm;text-align:center;font-family:T;font-size:30mm;line-height:1.15;color:#8B5017">Topla hrana na<br>vrhu Kopaonika</div>
<div class="abs" style="left:58mm;top:440mm;width:364mm;transform:rotate(-2deg)">{tiket}</div>
{out}'''
    css = """
.pol{background:#fff;padding:14mm 14mm 0;box-shadow:0 10mm 26mm rgba(28,83,137,.35)}
.pol .tp{position:absolute;left:50%;top:-12mm;width:90mm;height:26mm;transform:translateX(-50%) rotate(-3deg);background:rgba(169,208,245,.75);box-shadow:0 1mm 3mm rgba(0,0,0,.12)}
.pol .cap{font-family:T;font-size:34mm;line-height:1;color:#1C5389;text-align:center;padding:11mm 0 13mm}
.pol .cap small{display:block;font-family:M;font-weight:700;font-size:11mm;letter-spacing:.22em;text-transform:uppercase;color:#63A3E0;margin-top:3mm}
.pol .st{position:absolute;right:-6mm;width:118mm;height:118mm;z-index:2;border-radius:50%;background:#8B5017;border:3mm dashed #FCF5EC;outline:4mm solid #8B5017;
 display:flex;flex-direction:column;align-items:center;justify-content:center;transform:rotate(10deg);box-shadow:0 6mm 16mm rgba(0,0,0,.3)}
.pol .st b{font-family:O;font-weight:600;font-size:40mm;line-height:.95;color:#FCF5EC}
.pol .st i{font-style:normal;font-family:O;font-weight:500;font-size:14mm;letter-spacing:.2em;color:#F1D29F;text-transform:uppercase}
.tk{display:flex;align-items:center;justify-content:space-between;background:#1C5389;color:#fff;padding:12mm 22mm;margin-bottom:12mm;border-radius:6mm;position:relative;
 -webkit-mask:radial-gradient(circle 9mm at 0 50%,#0000 98%,#000) left/51% 100% no-repeat,radial-gradient(circle 9mm at 100% 50%,#0000 98%,#000) right/51% 100% no-repeat;box-shadow:0 6mm 16mm rgba(28,83,137,.3)}
.tk b{display:block;font-family:O;font-weight:700;text-transform:uppercase;font-size:34mm;line-height:1}
.tk small{display:block;font-size:11mm;font-weight:500;color:#DCEBFA;margin-top:2mm}
.tk em{font-style:normal;font-family:O;font-weight:600;font-size:60mm;line-height:1;color:#F1D29F}
"""
    strana("06_polaroidi", telo, css)

# ================================================================== 7  BRVNARA (prozori sa snegom)
def brvnara():
    n = 6; g = 24; x0 = 46; w = (W - 2 * x0 - (n - 1) * g) / n; y0 = 268; hh = 330
    out = ""
    for i, k in enumerate(SEST):
        url, poz = foto(k); ime, pod, cena = ST[k]
        x = x0 + i * (w + g)
        cap = ("<svg class='kapa' viewBox='0 0 100 20' preserveAspectRatio='none'><path d='M0,14 C6,2 16,4 22,9 C28,1 40,2 46,8 C54,0 66,3 72,9 C80,2 92,3 100,13 L100,20 L0,20 Z' fill='#fff'/></svg>")
        out += (f'<div class="abs pr0" style="left:{x:.1f}mm;top:{y0}mm;width:{w:.1f}mm;height:{hh}mm">'
                f'<div class="ph" style="position:absolute;inset:0;background-image:url({url});background-position:{poz}"></div></div>'
                f'<div class="abs ime" style="left:{x:.1f}mm;top:{y0+hh+16}mm;width:{w:.1f}mm">{ime}'
                f'{f"<small>{pod}</small>" if pod else "<small>&nbsp;</small>"}'
                f'{f"<span>{din(cena)}</span>" if cena else ""}</div>')
    pans = "".join(f'<div class="pb"><b>{a}</b><em>{eur(c)}</em><small>{b}</small></div>' for a, b, c in PANS)
    telo = f'''<div class="krem"></div>{planine(boje=("#EFE0CA", "#E7D3B6", "#F8EEDF"), visina=.35)}
{sneg(17, 60, blok=[(30, 250, 1500, 790), (560, 10, 970, 250), (40, 20, 520, 240), (1000, 20, 1500, 240)], boja="#FFFFFF", senka="#B98E5C", smin=6, smax=16)}
{logo(W/2-195, 14, 390)}
<div class="abs o" style="left:46mm;top:56mm;width:600mm;font-weight:700;font-size:52mm;line-height:1.05;color:#8B5017">Topla hrana<br>na vrhu Kopaonika</div>
<div class="abs o" style="left:48mm;top:184mm;font-weight:500;font-size:17mm;letter-spacing:.2em;color:#1C5389">Švedski sto · Grill · Burger · Pinsa</div>
<div class="abs" style="right:46mm;top:42mm;width:440mm">{pans}</div>
{out}'''
    css = """
.pr0{border-radius:999mm 999mm 10mm 10mm;overflow:hidden;border:7mm solid #8B5017;box-shadow:0 10mm 24mm rgba(139,80,23,.35),inset 0 0 0 2mm #C78D49}
.pr0 .kapa{position:absolute;left:-2mm;right:-2mm;top:-4mm;width:calc(100% + 4mm);height:40mm;filter:drop-shadow(0 1.5mm 1.5mm rgba(0,0,0,.25))}
.ime{text-align:center;font-family:O;font-weight:700;text-transform:uppercase;font-size:40mm;line-height:1;color:#8B5017;white-space:nowrap}
.ime small{display:block;font-weight:500;font-size:14mm;letter-spacing:.18em;color:#1C5389;margin-top:2mm}
.ime span{display:inline-block;margin-top:6mm;background:#1C5389;color:#fff;font-weight:600;font-size:40mm;padding:2mm 14mm 3mm;border-radius:30mm}
.pb{display:grid;grid-template-columns:1fr auto;align-items:baseline;border-bottom:1mm dashed #C78D49;padding:5mm 0 7mm}
.pb b{font-family:O;font-weight:700;text-transform:uppercase;font-size:34mm;line-height:1;color:#1C5389}
.pb em{font-style:normal;font-family:O;font-weight:600;font-size:54mm;line-height:1;color:#8B5017;grid-row:1/3;grid-column:2;align-self:center}
.pb small{font-size:11mm;font-weight:500;color:#8B5017}
"""
    strana("07_brvnara", telo, css)

# ================================================================== 8  MOZAIK
def mozaik():
    tw = W / 3; th = H / 2; out = ""
    raspored = [("dorucak", "dl"), ("rucak", "gc"), ("vecera", "dr"), ("pile", "gl"), ("burger", "dc"), ("pinsa", "gr")]
    for i, (k, mesto) in enumerate(raspored):
        url, poz = foto(k); ime, pod, cena = ST[k]
        x, y = (i % 3) * tw, (i // 3) * th
        vert = "top:26mm" if mesto[0] == "g" else "bottom:26mm"
        if mesto[1] == "l": hor = "left:26mm"
        elif mesto[1] == "r": hor = "right:26mm"
        else: hor = "left:50%;transform:translateX(-50%)"
        if k == "rucak": vert = "top:24mm"
        if k == "burger": vert = "bottom:24mm"
        cen = f'<em>{din(cena)}</em>' if cena else ""
        out += (f'<div class="abs ph" style="left:{x:.1f}mm;top:{y}mm;width:{tw+.5:.1f}mm;height:{th+.5}mm;background-image:url({url});background-position:{poz}">'
                f'<div class="lb" style="{vert};{hor}"><b>{ime}{f"<small>{pod}</small>" if pod else ""}</b>{cen}</div></div>')
    pans = "".join(f'<div class="mp"><b>{a}</b><em>{eur(c)}</em></div>' for a, b, c in PANS)
    R = 238
    telo = f'''{out}
<div class="abs kc" style="left:{W/2-R}mm;top:{H/2-R}mm;width:{2*R}mm;height:{2*R}mm"></div>
<svg class="abs" style="left:{W/2-R}mm;top:{H/2-R}mm" width="{2*R}mm" height="{2*R}mm" viewBox="0 0 {2*R} {2*R}"><defs><clipPath id="kk"><circle cx="{R}" cy="{R}" r="{R-10}"/></clipPath>
<filter id="sh"><feDropShadow dx="0" dy="1" stdDeviation="1.4" flood-color="#6E9FD0" flood-opacity=".6"/></filter></defs>
<g clip-path="url(#kk)">{"".join(pahulja(R+random.Random(i).uniform(-R*.85,R*.85), R+random.Random(i+50).uniform(-R*.85,R*.85), random.Random(i+9).choice([7,10,13]), i*7, .9, "#FFFFFF") for i in range(26))}</g></svg>
{logo(W/2-170, H/2-R+40, 340)}
<div class="abs" style="left:{W/2-150}mm;top:{H/2+62}mm;width:300mm">{pans}</div>'''
    css = """
.lb{position:absolute;background:#fff;padding:9mm 18mm;display:flex;align-items:center;gap:16mm;box-shadow:0 5mm 16mm rgba(0,0,0,.35);border-radius:3mm;white-space:nowrap}
.lb b{font-family:O;font-weight:700;text-transform:uppercase;font-size:40mm;line-height:.98;color:#1C5389}
.lb b small{display:block;font-weight:500;font-size:16mm;letter-spacing:.14em;color:#63A3E0;margin-top:2mm}
.lb em{font-style:normal;font-family:O;font-weight:600;font-size:60mm;line-height:1;color:#8B5017}
.kc{border-radius:50%;background:radial-gradient(circle,#F6FBFF 0%,#E3F0FC 100%);border:10mm solid #fff;box-shadow:0 0 0 3mm #1C5389,0 14mm 40mm rgba(0,0,0,.45)}
.mp{display:flex;justify-content:space-between;align-items:baseline;border-top:1mm solid #A9CBEE;padding:4mm 6mm}
.mp b{font-family:O;font-weight:700;text-transform:uppercase;font-size:26mm;color:#1C5389;line-height:1}
.mp em{font-style:normal;font-family:O;font-weight:600;font-size:42mm;color:#8B5017;line-height:1}
"""
    strana("08_mozaik", telo, css)

if __name__ == "__main__":
    for f in IZVOZ.glob("*"):
        f.unlink()
    ekrani(False); ekrani(True); zid(); krugovi(False); krugovi(True); polaroid(); brvnara(); mozaik()
