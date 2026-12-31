#!/usr/bin/env python3
"""Vertikalni meni Salaš Ekspres, 80 x 153 cm (800 x 1530 mm), tema Zimska bajka (svetlo plavo, pahulje).

Svaki stil u dve verzije naslova: "All you can eat" i "Švedski sto".
Pokretanje (iz ovog foldera):  python3 napravi.py && node render.js
"""
import pathlib, random

OVDE = pathlib.Path(__file__).resolve().parent
KOREN = OVDE.parent.parent
IZVOZ = OVDE / "izvoz"; IZVOZ.mkdir(exist_ok=True)
FONT = (KOREN / "public/assets/fonts").as_uri()
FONT2 = (KOREN / "reklame/153x80/fontovi").as_uri()
FOTO = KOREN / "reklame/153x80/foto"
LOGO_T = (KOREN / "public/assets/img/salas_t.svg").as_uri()
LOGO_W = (KOREN / "public/assets/img/salas_w.svg").as_uri()
W, H = 800, 1530

# ------------------------------------------------------------------ sadržaj (cene konačne; None = cena još nije poznata)
NASLOV = {"all_you_can_eat": ("All you", "can eat"), "svedski_sto": ("Švedski", "sto")}
SVEDSKI = [("Doručak", "850", "u_dorucak", "50% 50%"), ("Ručak", "1.800", "u_rucak", "35% 60%"), ("Večera", "1.800", "u_vecera2", "50% 40%")]
GLAVNO = [("Pinsa", None, "u_pinsa", "55% 55%"), ("Grill pile celo", "3.500", "u_pile", "45% 50%")]
SLATKO = [("Pekara", "u_pekara2", "50% 60%"), ("Kolači Stamenković", "u_kolaci", "50% 55%")]
PANS = [("Pansion", "35"), ("Polupansion", "24")]

def ft(ime): return (FOTO / f"{ime}.jpg").as_uri()
def cena(c, v="din"):
    return f'{c if c else "XXX"}<span class="v">{v}</span>'

CSS = """
@font-face{font-family:M;font-weight:500;src:url(@F/montserrat-latin-500-normal.woff2)}
@font-face{font-family:M;font-weight:500;src:url(@F/montserrat-latin-ext-500-normal.woff2);unicode-range:U+0100-024F}
@font-face{font-family:M;font-weight:700;src:url(@F/montserrat-latin-700-normal.woff2)}
@font-face{font-family:M;font-weight:700;src:url(@F/montserrat-latin-ext-700-normal.woff2);unicode-range:U+0100-024F}
@font-face{font-family:M;font-weight:800;src:url(@F/montserrat-latin-800-normal.woff2)}
@font-face{font-family:M;font-weight:800;src:url(@F/montserrat-latin-ext-800-normal.woff2);unicode-range:U+0100-024F}
@font-face{font-family:T;src:url(@F/titan-one-latin-400-normal.woff2)}
@font-face{font-family:T;src:url(@H/titan-one-latin-ext-400-normal.woff2);unicode-range:U+0100-024F}
@font-face{font-family:O;font-weight:500;src:url(@G/oswald-latin-500-normal.woff2)}
@font-face{font-family:O;font-weight:500;src:url(@G/oswald-latin-ext-500-normal.woff2);unicode-range:U+0100-024F}
@font-face{font-family:O;font-weight:600;src:url(@G/oswald-latin-600-normal.woff2)}
@font-face{font-family:O;font-weight:600;src:url(@G/oswald-latin-ext-600-normal.woff2);unicode-range:U+0100-024F}
@font-face{font-family:O;font-weight:700;src:url(@G/oswald-latin-700-normal.woff2)}
@font-face{font-family:O;font-weight:700;src:url(@G/oswald-latin-ext-700-normal.woff2);unicode-range:U+0100-024F}
@page{size:800mm 1530mm;margin:0}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:800mm;height:1530mm;overflow:hidden}
body{font-family:M,sans-serif;color:#1C5389;position:relative;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.abs{position:absolute}
.ph{background-size:cover;background-repeat:no-repeat}
.v{font-size:.45em;font-weight:700;margin-left:.15em;letter-spacing:0}
.nebo{position:absolute;inset:0;background:linear-gradient(180deg,#EEF6FE 0%,#D3E7F9 100%)}
.T{font-family:T;line-height:.95}
.O{font-family:O;text-transform:uppercase;line-height:1}
.fit{white-space:nowrap;display:inline-block}
.row{display:flex;align-items:center}
.col{display:flex;flex-direction:column}
.cx{display:flex;align-items:center;justify-content:center}
""".replace("@F", FONT).replace("@G", FONT2).replace("@H", (OVDE / "fontovi").as_uri())

# fit: tekst se skalira da popuni širinu roditelja (najviše data-max mm)
FIT_JS = """<script>
document.fonts.ready.then(()=>{for(const e of document.querySelectorAll('.fit')){
 const p=e.parentElement, cilj=p.clientWidth, max=+(e.dataset.max||9999)*96/25.4;
 let f=parseFloat(getComputedStyle(e).fontSize); e.style.fontSize=f+'px';
 f=f*cilj/e.scrollWidth; e.style.fontSize=Math.min(f,max)+'px'}
 document.body.dataset.gotovo=1});
</script>"""

def strana(ime, telo, css=""):
    s = f'<!DOCTYPE html><html lang="sr"><head><meta charset="utf-8"><style>{CSS}{css}</style></head><body>{telo}{FIT_JS}</body></html>'
    (IZVOZ / f"{ime}.html").write_text(s, encoding="utf-8")
    print("napravljeno:", ime)

def logo(x, y, w, beli=False, extra=""):
    return f'<img class="abs" src="{LOGO_W if beli else LOGO_T}" style="left:{x}mm;top:{y}mm;width:{w}mm;{extra}">'

# ------------------------------------------------------------------ sneg i planine (tema sa flajera)
def pahulja(x, y, s, rot, op, boja):
    k = ""
    for i in range(6):
        a = rot + i * 60
        k += (f'<g transform="rotate({a:.1f} {x:.1f} {y:.1f})"><line x1="{x:.1f}" y1="{y:.1f}" x2="{x:.1f}" y2="{y-s:.1f}"/>'
              f'<polyline points="{x-s*.28:.1f},{y-s*.78:.1f} {x:.1f},{y-s*.55:.1f} {x+s*.28:.1f},{y-s*.78:.1f}" fill="none"/></g>')
    return f'<g stroke="{boja}" stroke-width="{s*0.13:.2f}" stroke-linecap="round" opacity="{op:.2f}" filter="url(#sh)">{k}</g>'

def sneg(seed, n, blok=(), boja="#FFFFFF", senka="#6E9FD0", smin=7, smax=22):
    r = random.Random(seed); out = ""; mesta = []; pok = 0
    while len(mesta) < n and pok < 30000:
        pok += 1
        x, y = r.uniform(4, W - 4), r.uniform(4, H - 4)
        s = r.choice([smin * .6, smin, (smin + smax) / 2, smax * .8, smax])
        if any(a - s < x < c + s and b - s < y < d + s for a, b, c, d in blok): continue
        if any((x - px) ** 2 + (y - py) ** 2 < (s + ps + 18) ** 2 for px, py, ps in mesta): continue
        mesta.append((x, y, s))
        if s < smin: out += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{s*.35:.1f}" fill="{boja}" opacity=".9" filter="url(#sh)"/>'
        else: out += pahulja(x, y, s, r.uniform(0, 60), r.uniform(.7, .95), boja)
    return (f'<svg class="abs" style="left:0;top:0" width="{W}mm" height="{H}mm" viewBox="0 0 {W} {H}">'
            f'<defs><filter id="sh" x="-50%" y="-50%" width="200%" height="200%"><feDropShadow dx="0" dy="1.2" stdDeviation="1.6" flood-color="{senka}" flood-opacity=".55"/></filter></defs>{out}</svg>')

def planine(dno=H, visina=170, boje=("#C3DCF3", "#A9CBEE", "#E9F3FD"), seed=0):
    out = ""
    for (s, f, amp, n), col in zip([(3, 1.0, 1.0, 5), (7, .7, .8, 7), (11, .35, .4, 5)], boje):
        r = random.Random(s + seed); pts = []; x = -10
        while x < W + 20:
            vis = visina * f * (r.uniform(.55, 1) if len(pts) % 2 == 0 else r.uniform(.1, .4))
            pts.append((x, dno - vis)); x += r.uniform(W / n * .6, W / n * 1.4)
        d = f"M-10,{dno+10} " + " ".join(f"L{a:.1f},{b:.1f}" for a, b in pts) + f" L{W+20},{dno+10} Z"
        out += f'<path d="{d}" fill="{col}"/>'
    return f'<svg class="abs" style="left:0;top:0" width="{W}mm" height="{H}mm" viewBox="0 0 {W} {H}">{out}</svg>'

def snezna_kapa(x, y, w, h=34, seed=1):
    r = random.Random(seed); n = max(4, int(w / 70)); d = f"M0,{h} "
    for i in range(n):
        a = w * i / n; b = w * (i + 1) / n
        d += f"C{a+(b-a)*.1:.1f},{h*r.uniform(.05,.3):.1f} {a+(b-a)*.9:.1f},{h*r.uniform(.05,.3):.1f} {b:.1f},{h*r.uniform(.55,.8):.1f} "
    d += f"L{w},{h} Z"
    return (f'<svg class="abs" style="left:{x}mm;top:{y}mm;filter:drop-shadow(0 1.2mm 1.2mm rgba(28,83,137,.25))" width="{w}mm" height="{h}mm" '
            f'viewBox="0 0 {w} {h}"><path d="{d}" fill="#fff"/></svg>')

def naslov_2(v, sirina, boja="#1C5389", senka="#fff", fam="T", max1=160, max2=160):
    a, b = NASLOV[v]
    cl = "T" if fam == "T" else "O"
    up = "" if fam == "T" else ";font-weight:700"
    return (f'<div style="width:{sirina}mm;text-align:center"><div class="{cl}"><span class="fit" data-max="{max1}" style="font-size:100mm;color:{boja};text-shadow:0 1.6mm 0 {senka}{up}">{a}</span></div>'
            f'<div class="{cl}"><span class="fit" data-max="{max2}" style="font-size:100mm;color:{boja};text-shadow:0 1.6mm 0 {senka}{up}">{b}</span></div></div>')

# ================================================================== 1 SNEŽNI MENI (čist, bela kartica)
def snezni(v):
    css = """.k{position:absolute;left:44mm;top:40mm;width:712mm;height:1350mm;background:rgba(255,255,255,.93);border-radius:44mm;
box-shadow:0 6mm 18mm rgba(28,83,137,.18),inset 0 0 0 2.4mm #fff,inset 0 0 0 4mm #A9CBEE}
.st{display:flex;align-items:baseline;font-size:40mm;font-weight:800;color:#1C5389}
.st .t{flex:1;border-bottom:1.6mm dotted #A9CBEE;margin:0 6mm;transform:translateY(-3mm)}
.st .c{font-family:O;font-weight:700;font-size:50mm;color:#8B5017}
.sek{font-family:O;font-weight:600;font-size:24mm;letter-spacing:.28em;color:#63A3E0;text-transform:uppercase;display:flex;align-items:center;gap:6mm}
.sek:before,.sek:after{content:"";flex:1;height:1.2mm;background:#D3E7F9}
.pil{flex:1;border-radius:24mm;padding:9mm 0;text-align:center;background:linear-gradient(180deg,#2266A6,#1C5389);color:#fff}"""
    red = lambda n, c, val="din": f'<div class="st"><span>{n}</span><span class="t"></span><span class="c">{cena(c, val)}</span></div>'
    meni = (f'<div class="sek">Doručak · ručak · večera</div>'
            + "".join(red(n, c) for n, c, *_ in SVEDSKI)
            + '<div class="sek" style="margin-top:8mm">Sa roštilja i iz peći</div>'
            + "".join(red(n, c) for n, c, *_ in GLAVNO)
            + '<div class="sek" style="margin-top:8mm">Slatko i sveže</div>'
            + '<div style="font-size:36mm;font-weight:800;text-align:center;line-height:1.3">Pekara &nbsp;·&nbsp; <span style="color:#8B5017">Kolači Stamenković</span></div>')
    pans = "".join(f'<div class="pil"><div style="font-size:24mm;font-weight:700;opacity:.85">{n}</div><div class="O" style="font-size:68mm;font-weight:700;margin-top:2mm">{cena(c,"€")}</div></div>' for n, c in PANS)
    telo = f'''<div class="nebo"></div>{sneg(4, 60, blok=[(40, 36, 760, 1354)])}{planine(H, 200)}
<div class="k"></div>{snezna_kapa(70, 22, 660, 40, 3)}
{logo(170, 78, 460)}
<div class="abs" style="left:110mm;top:380mm">{naslov_2(v, 580, max1=125, max2=125)}</div>
<div class="abs col" style="left:100mm;top:640mm;width:600mm;gap:6mm">{meni}</div>
<div class="abs row" style="left:100mm;top:1238mm;width:600mm;gap:16mm">{pans}</div>'''
    strana(f"1_snezni_meni_{v}", telo, css)

# ================================================================== 2 FOTO KRUGOVI (fotografije u krugu pored stavki)
def foto_krugovi(v):
    css = """.r{display:flex;align-items:center;gap:22mm}
.f{width:124mm;height:124mm;border-radius:50%;flex:none;background-size:cover;box-shadow:0 0 0 5mm #fff,0 0 0 7mm #A9CBEE,0 5mm 14mm rgba(28,83,137,.25)}
.n{font-family:T;font-size:46mm;line-height:1;color:#1C5389}
.p{font-family:O;font-weight:700;font-size:46mm;color:#fff;background:#8B5017;border-radius:14mm;padding:2mm 11mm;display:inline-block;margin-top:4mm}
.mal{font-size:19mm;font-weight:700;color:#63A3E0;letter-spacing:.1em;text-transform:uppercase;margin-top:3mm}
.traka{position:absolute;left:-20mm;width:840mm;height:110mm;background:linear-gradient(180deg,#2266A6,#1C5389);transform:rotate(-3deg);box-shadow:0 5mm 0 #A9CBEE}"""
    def r(n, c, img, poz, mal="", val="din"):
        cc = f'<div class="p">{cena(c, val)}</div>' if c is not False else ""
        return f'<div class="r"><div class="f" style="background-image:url({ft(img)});background-position:{poz}"></div><div><div class="n">{n}</div>{f"<div class=mal>{mal}</div>" if mal else ""}{cc}</div></div>'
    kol1 = "".join(r(n, c, i, p) for n, c, i, p in SVEDSKI)
    kol2 = "".join(r(n, c, i, p) for n, c, i, p in GLAVNO) + r("Pekara &amp; kolači", False, "u_pekara2", "50% 60%", "Kolači Stamenković")
    a, b = NASLOV[v]
    telo = f'''<div class="nebo"></div>{sneg(9, 70, blok=[(0, 300, 800, 430), (60, 470, 760, 1440)])}{planine(H, 150, seed=2)}
{logo(185, 30, 430)}
<div class="traka" style="top:315mm"></div>
<div class="abs cx" style="left:0;top:300mm;width:800mm;height:130mm;transform:rotate(-3deg)">
 <span class="T" style="font-size:96mm;color:#fff;text-shadow:0 1.4mm 0 #0E2236">{a} {b}</span></div>
<div class="abs col" style="left:80mm;top:480mm;gap:30mm">{kol1}{kol2}</div>
<div class="abs row" style="left:60mm;top:1405mm;width:680mm;gap:14mm;justify-content:center">
 {"".join(f'<div style="background:#fff;border-radius:22mm;padding:6mm 18mm;box-shadow:0 0 0 2mm #A9CBEE"><span style="font-size:26mm;font-weight:800">{n}</span> <span class="O" style="font-size:54mm;font-weight:700;color:#8B5017">{cena(c,"€")}</span></div>' for n, c in PANS)}</div>'''
    strana(f"2_foto_krugovi_{v}", telo, css)

# ================================================================== 3 LEDENE TABLE (kao ekrani u restoranu, ali svetlo)
def ledene_table(v):
    css = """.t{position:absolute;border-radius:22mm;overflow:hidden;background:#fff;box-shadow:0 0 0 3mm #fff,0 0 0 5mm #A9CBEE,0 6mm 16mm rgba(28,83,137,.2)}
.t .ph{position:absolute;inset:0 0 auto 0}
.t .tr{position:absolute;left:0;right:0;bottom:0;background:linear-gradient(180deg,#2266A6,#1C5389);color:#fff;display:flex;align-items:center;justify-content:space-between;padding:0 14mm}
.t .nm{font-family:O;font-weight:700;text-transform:uppercase;font-size:40mm;letter-spacing:.02em}
.t .pr{font-family:O;font-weight:700;font-size:48mm;color:#F1D29F}"""
    def tab(x, y, w, h, n, c, img, poz, trh=78, sz=None, csz=48):
        pr = f'<span class="pr" style="font-size:{csz}mm;white-space:nowrap">{cena(c)}</span>' if c is not False else ""
        st = f"font-size:{sz}mm" if sz else ""
        return (f'<div class="t abs" style="left:{x}mm;top:{y}mm;width:{w}mm;height:{h}mm"><div class="ph" style="height:{h-trh}mm;background-image:url({ft(img)});background-position:{poz}"></div>'
                f'<div class="tr" style="height:{trh}mm"><span class="nm" style="{st}">{n}</span>{pr}</div></div>')
    g = 24; x1 = 50; w2 = (700 - g) / 2
    y = 470
    t = tab(x1, y, 700, 250, "Doručak", "850", "u_dorucak", "50% 50%")
    y += 250 + g
    t += tab(x1, y, w2, 250, "Ručak", "1.800", "u_rucak", "35% 60%", sz=36) + tab(x1 + w2 + g, y, w2, 250, "Večera", "1.800", "u_vecera2", "50% 40%", sz=36)
    y += 250 + g
    t += tab(x1, y, w2, 250, "Pinsa", "1.190–1.490", "u_pinsa", "55% 55%", sz=36, csz=35) + tab(x1 + w2 + g, y, w2, 250, "Grill pile", "3.500", "u_pile", "45% 50%", sz=34)
    y += 250 + g
    t += tab(x1, y, w2, 200, "Pekara", False, "u_pekara2", "50% 60%", 70) + tab(x1 + w2 + g, y, w2, 200, "Kolači Stamenković", False, "u_kolaci", "50% 55%", 70, 25)
    a, b = NASLOV[v]
    telo = f'''<div class="nebo"></div>{sneg(21, 60, blok=[(30, 450, 770, 1300)])}{planine(H, 140, seed=5)}
{logo(40, 40, 330)}
<div class="abs" style="left:390mm;top:60mm;width:370mm;text-align:center">
 <div class="O" style="font-weight:700"><span class="fit" data-max="150" style="font-size:100mm">{a}</span></div>
 <div class="O" style="font-weight:700;color:#8B5017"><span class="fit" data-max="{112 if v == "svedski_sto" else 150}" style="font-size:100mm">{b}</span></div></div>
<div class="abs" style="left:50mm;top:300mm;width:700mm;height:130mm;border-radius:22mm;background:#fff;box-shadow:0 0 0 2.4mm #A9CBEE;display:flex;align-items:center;justify-content:space-around">
 {"".join(f'<div style="text-align:center"><div style="font-size:22mm;font-weight:800;letter-spacing:.06em;text-transform:uppercase">{n}</div><div class="O" style="font-size:64mm;font-weight:700;color:#8B5017">{cena(c,"€")}</div></div>' for n, c in PANS)}</div>
{t}'''
    strana(f"3_ledene_table_{v}", telo, css)

# ================================================================== 4 VELIKA SLOVA (naslov preko cele table, viralno)
def velika_slova(v):
    css = """.m{display:flex;justify-content:space-between;align-items:baseline;font-size:36mm;font-weight:800;padding:4mm 0;border-bottom:1.4mm solid #D3E7F9}
.m .c{font-family:O;font-weight:700;font-size:46mm;color:#8B5017}"""
    a, b = NASLOV[v]
    fot = lambda img, poz, x, y, d, r: (f'<div class="abs ph" style="left:{x}mm;top:{y}mm;width:{d}mm;height:{d}mm;border-radius:50%;background-image:url({ft(img)});'
                                        f'background-position:{poz};transform:rotate({r}deg);box-shadow:0 0 0 6mm #fff,0 8mm 20mm rgba(28,83,137,.3)"></div>')
    red = lambda n, c, val="din": f'<div class="m"><span>{n}</span><span class="c">{cena(c, val) if c is not False else ""}</span></div>'
    meni = "".join(red(n, c) for n, c, *_ in SVEDSKI + GLAVNO) + red("Pekara · Kolači Stamenković", False)
    telo = f'''<div class="nebo"></div>{sneg(33, 70, blok=[(40, 220, 760, 1440)])}{planine(H, 130, seed=9)}
{logo(230, 30, 340)}
<div class="abs" style="left:30mm;top:250mm;width:740mm">
 <div class="O" style="font-weight:700;line-height:.86"><span class="fit" style="font-size:100mm;color:#1C5389">{a}</span></div>
 <div class="O" style="font-weight:700;line-height:.86;text-align:center"><span class="fit" data-max="300" style="font-size:100mm;color:#63A3E0">{b}</span></div></div>
{fot("u_pile", "45% 50%", 570, 700, 190, -6)}{fot("u_pinsa", "55% 55%", 30, 720, 150, 8)}
<div class="abs" style="left:70mm;top:870mm;width:660mm;background:rgba(255,255,255,.94);border-radius:30mm;padding:14mm 36mm 16mm;box-shadow:0 0 0 2.4mm #A9CBEE">{meni}
 <div class="row" style="justify-content:space-around;margin-top:8mm">{"".join(f'<div style="text-align:center"><div style="font-size:22mm;font-weight:800;text-transform:uppercase;letter-spacing:.06em">{n}</div><div class="O" style="font-size:56mm;font-weight:700;color:#1C5389">{cena(c,"€")}</div></div>' for n, c in PANS)}</div></div>'''
    strana(f"4_velika_slova_{v}", telo, css)

# ================================================================== 5 RAČUN (meni kao dugačak račun, zabavno za slikanje)
def racun(v):
    css = """.rc{position:absolute;left:100mm;top:330mm;width:580mm;background:#fff;padding:40mm 40mm 30mm;font-family:O;font-weight:500;color:#1C3550;
box-shadow:0 10mm 30mm rgba(28,83,137,.28);transform:rotate(-1.5deg)}
.rc:after{content:"";position:absolute;left:0;right:0;bottom:-14mm;height:14mm;background:linear-gradient(-45deg,transparent 7mm,#fff 0),linear-gradient(45deg,transparent 7mm,#fff 0);background-size:14mm 14mm;background-repeat:repeat-x}
.l{display:flex;justify-content:space-between;font-size:40mm;line-height:1.5;text-transform:uppercase}
.l .t{flex:1;overflow:hidden;white-space:nowrap;margin:0 4mm;color:#A9CBEE}
.l .t:after{content:"................................................................"}
.cr{border-top:1.6mm dashed #A9CBEE;margin:12mm 0}
.mal{font-size:22mm;letter-spacing:.12em;text-align:center;text-transform:uppercase;color:#63A3E0}"""
    a, b = NASLOV[v]
    l = lambda n, c, val="din": f'<div class="l"><span>{n}</span><span class="t"></span><span>{(c if c else "XXX") + " " + val if c is not False else "✓"}</span></div>'
    telo = f'''<div class="nebo"></div>{sneg(44, 75, blok=[(90, 300, 720, 1460)])}{planine(H, 150, seed=11)}
{logo(200, 25, 400)}
<div class="rc">
 <div style="text-align:center"><div class="O" style="font-weight:700"><span class="fit" data-max="130" style="font-size:100mm;color:#1C5389">{a} {b}</span></div></div>
 <div class="mal" style="margin-top:6mm">Salaš Ekspres · Kopaonik</div>
 <div class="cr"></div>
 {"".join(l(n, c) for n, c, *_ in SVEDSKI)}
 <div class="cr"></div>
 {"".join(l(n, c) for n, c, *_ in GLAVNO)}
 {l("Pekara", False)}{l("Kolači Stamenković", False)}
 <div class="cr"></div>
 {"".join(l(n, c, "€") for n, c in PANS)}
 <div class="cr"></div>
 <div class="l" style="font-weight:700;font-size:50mm"><span>Ukupno</span><span class="t"></span><span style="color:#8B5017">Sit 100%</span></div>
 <svg viewBox="0 0 200 30" style="width:100%;height:50mm;margin-top:10mm">{"".join(f'<rect x="{x}" y="0" width="{w}" height="30" fill="#1C3550"/>' for x, w in [(i*4.2, random.Random(i).choice([1,1.5,2.5])) for i in range(47)])}</svg>
</div>'''
    strana(f"5_racun_{v}", telo, css)

if __name__ == "__main__":
    for f in IZVOZ.glob("*"): f.unlink()
    for v in NASLOV:
        for fn in (snezni, foto_krugovi, ledene_table, velika_slova, racun):
            fn(v)
