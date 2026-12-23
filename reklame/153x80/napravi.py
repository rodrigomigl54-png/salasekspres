#!/usr/bin/env python3
"""Reklama Salaš Ekspres, 153 x 80 cm (1530 x 800 mm), više varijanti.

Pokretanje:  python3 reklame/153x80/napravi.py
Pravi HTML za svaku varijantu u izvoz/, a render.js od njih pravi PDF (za štampu) i PNG (pregled).
Fotografije: foto/<ime>.jpg; ako nje nema, koristi se foto/<ime>_tvoja.jpg (isečak sa tvojih slika).
"""
import pathlib, random, math, html

OVDE = pathlib.Path(__file__).resolve().parent
KOREN = OVDE.parent.parent
IZVOZ = OVDE / "izvoz"; IZVOZ.mkdir(exist_ok=True)
FONT = (KOREN / "public/assets/fonts").as_uri()
IMG = (KOREN / "public/assets/img").as_uri()
BREND = (OVDE / "brend").as_uri()
W, H = 1530, 800

def foto(ime):
    for f in (OVDE / "foto" / f"{ime}.jpg", OVDE / "foto" / f"{ime}_tvoja.jpg"):
        if f.exists():
            return f.as_uri()
    raise SystemExit("nema fotografije: " + ime)

# Stavke sa tabli (cene konačne). None = cena nije poznata, ne ispisuje se.
ST = {
 "dorucak": dict(ime="Doručak", pod="Švedski sto", cena="850", poz="50% 60%"),
 "rucak": dict(ime="Ručak", pod="Švedski sto", cena="1.800", poz="50% 55%"),
 "vecera": dict(ime="Večera", pod="Švedski sto", cena="1.800", poz="50% 50%"),
 "grill": dict(ime="Grill pile", pod="", cena="3.500", poz="50% 50%"),
 "burger": dict(ime="Burger", pod="", cena=None, poz="55% 50%"),
 "pinsa": dict(ime="Pinsa bar", pod="", cena=None, poz="50% 50%"),
}
PANS = [("Pansion", "doručak, ručak, večera", "4.095"), ("Polupansion", "doručak, večera", "2.808")]

# ---------------------------------------------------------------- zajednički CSS
CSS = f"""
@font-face{{font-family:M;font-weight:500;src:url({FONT}/montserrat-latin-500-normal.woff2)}}
@font-face{{font-family:M;font-weight:500;src:url({FONT}/montserrat-latin-ext-500-normal.woff2);unicode-range:U+0100-024F}}
@font-face{{font-family:M;font-weight:700;src:url({FONT}/montserrat-latin-700-normal.woff2)}}
@font-face{{font-family:M;font-weight:700;src:url({FONT}/montserrat-latin-ext-700-normal.woff2);unicode-range:U+0100-024F}}
@font-face{{font-family:M;font-weight:800;src:url({FONT}/montserrat-latin-800-normal.woff2)}}
@font-face{{font-family:M;font-weight:800;src:url({FONT}/montserrat-latin-ext-800-normal.woff2);unicode-range:U+0100-024F}}
@font-face{{font-family:T;src:url({FONT}/titan-one-latin-400-normal.woff2)}}
@page{{size:{W}mm {H}mm;margin:0}}
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:{W}mm;height:{H}mm;overflow:hidden}}
body{{font-family:M,sans-serif;color:#1C5389;position:relative;-webkit-print-color-adjust:exact;print-color-adjust:exact}}
.abs{{position:absolute}}
.ph{{background-size:cover;background-repeat:no-repeat}}
.din{{font-size:.45em;font-weight:700;margin-left:.15em}}
.fogT{{font-family:T;color:#1E7A3C;line-height:1;transform:rotate(-4deg);white-space:nowrap}}
.fogS{{font-weight:800;color:#1E7A3C;letter-spacing:.32em;padding-left:.32em}}
"""

# ---------------------------------------------------------------- pahulje i planine (tema sa flajera)
def pahulja(x, y, s, rot, op, boja="#FFFFFF"):
    kraci = ""
    for k in range(6):
        a = rot + k * 60
        kraci += (f'<g transform="rotate({a:.1f} {x:.1f} {y:.1f})"><line x1="{x:.1f}" y1="{y:.1f}" x2="{x:.1f}" y2="{y-s:.1f}"/>'
                  f'<polyline points="{x-s*.28:.1f},{y-s*.78:.1f} {x:.1f},{y-s*.55:.1f} {x+s*.28:.1f},{y-s*.78:.1f}" fill="none"/></g>')
    return f'<g stroke="{boja}" stroke-width="{s*0.13:.2f}" stroke-linecap="round" opacity="{op:.2f}" filter="url(#sh)">{kraci}</g>'

def sneg(seed=5, n=110, blok=(), boja="#FFFFFF", senka="#6E9FD0", min_s=8, max_s=26):
    r = random.Random(seed); out = ""; mesta = []; pok = 0
    while len(mesta) < n and pok < 20000:
        pok += 1
        x, y = r.uniform(5, W - 5), r.uniform(5, H - 5)
        s = r.choice([min_s * .6, min_s, (min_s + max_s) / 2, max_s * .8, max_s])
        if any(a - s < x < c + s and b - s < y < d + s for a, b, c, d in blok): continue
        if any((x - px) ** 2 + (y - py) ** 2 < (s + ps + 22) ** 2 for px, py, ps in mesta): continue
        mesta.append((x, y, s))
        if s < min_s: out += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{s*.35:.1f}" fill="{boja}" opacity=".9" filter="url(#sh)"/>'
        else: out += pahulja(x, y, s, r.uniform(0, 60), r.uniform(.7, .95), boja)
    return (f'<svg class="abs" style="inset:0" width="{W}mm" height="{H}mm" viewBox="0 0 {W} {H}">'
            f'<defs><filter id="sh" x="-50%" y="-50%" width="200%" height="200%"><feDropShadow dx="0" dy="1.2" stdDeviation="1.6" flood-color="{senka}" flood-opacity=".55"/></filter></defs>{out}</svg>')

def planine(boje=("#C3DCF3", "#A9CBEE", "#E9F3FD"), kape="#F4F9FE", visina=1.0):
    out = ""
    for (seed, base, amp, n), col in zip([(3, 690, 150, 9), (7, 740, 120, 12), (11, 790, 60, 8)], boje):
        r = random.Random(seed); pts = []; x = -10
        while x < W + 20:
            pts.append((x, H - (H - base) * visina - (r.uniform(.2, 1) * amp if len(pts) % 2 == 0 else r.uniform(0, .35) * amp) * visina))
            x += r.uniform(W / n * .6, W / n * 1.4)
        d = f"M-10,{H+10} " + " ".join(f"L{a:.1f},{b:.1f}" for a, b in pts) + f" L{W+20},{H+10} Z"
        out += f'<path d="{d}" fill="{col}"/>'
    return f'<svg class="abs" style="inset:0" width="{W}mm" height="{H}mm" viewBox="0 0 {W} {H}">{out}</svg>'

NEBO = "background:linear-gradient(180deg,#EEF6FE 0%,#D3E7F9 100%)"

def strana(ime, telo, css=""):
    s = f'<!DOCTYPE html><html lang="sr"><head><meta charset="utf-8"><style>{CSS}{css}</style></head><body>{telo}</body></html>'
    (IZVOZ / f"{ime}.html").write_text(s, encoding="utf-8")
    print("napravljeno:", ime)

def cena_html(c, din=True):
    return f'{c}<span class="din">din</span>' if din else c

LOGO_T = f"{IMG}/salas_t.svg"
LOGO_W = f"{IMG}/salas_w.svg"
PINSA = f"{BREND}/t_pinsa.png"

# ================================================================ V1  Zimska bajka: kartice
def v1():
    kartice = ""
    redosled = ["dorucak", "rucak", "vecera", "grill", "burger", "pinsa"]
    x0, y0, kw, kh, g = 520, 40, 315, 352, 22
    for i, k in enumerate(redosled):
        s = ST[k]; x = x0 + (i % 3) * (kw + g); y = y0 + (i // 3) * (kh + g)
        cena = f'<div class="kc">{cena_html(s["cena"])}</div>' if s["cena"] else ""
        pod = f'<div class="kp">{s["pod"]}</div>' if s["pod"] else ""
        kartice += (f'<div class="abs k" style="left:{x}mm;top:{y}mm;width:{kw}mm;height:{kh}mm">'
                    f'<div class="ph kf" style="background-image:url({foto(k)});background-position:{s["poz"]}"></div>'
                    f'<div class="kt"><div><div class="kn">{s["ime"]}</div>{pod}</div>{cena}</div></div>')
    pans = "".join(f'<div class="pr"><div><b>{a}</b><small>{b}</small></div><em>{cena_html(c)}</em></div>' for a, b, c in PANS)
    telo = f'''<div class="abs" style="inset:0;{NEBO}"></div>{planine(visina=.55)}{sneg(5, 70, blok=[(500, 20, 1510, 780), (40, 20, 480, 780)])}
<img class="abs" src="{LOGO_T}" style="left:50mm;top:45mm;width:420mm">
<div class="abs pans" style="left:50mm;top:390mm;width:420mm">
<div class="pk">Mogućnost pansionskog<br>i polupansionskog menija</div>{pans}</div>
{kartice}'''
    css = """
.k{background:#fff;border-radius:22mm;overflow:hidden;box-shadow:0 8mm 22mm rgba(28,83,137,.22);display:flex;flex-direction:column}
.kf{flex:1}
.kt{height:96mm;display:flex;align-items:center;justify-content:space-between;padding:0 18mm;gap:8mm}
.kn{font-weight:800;font-size:31mm;line-height:1;white-space:nowrap}
.kp{font-weight:700;font-size:12mm;letter-spacing:.18em;text-transform:uppercase;color:#63A3E0;margin-top:4mm}
.kc{font-weight:800;font-size:36mm;white-space:nowrap;color:#1C5389}
.pans{background:#1C5389;color:#fff;border-radius:22mm;padding:22mm 24mm;box-shadow:0 8mm 22mm rgba(28,83,137,.3)}
.pk{font-weight:800;font-size:17mm;line-height:1.25;color:#A9D0F5;margin-bottom:10mm}
.pr{display:flex;align-items:center;justify-content:space-between;padding:9mm 0;border-top:.8mm solid rgba(169,208,245,.35)}
.pr b{display:block;font-weight:800;font-size:30mm;line-height:1}.pr small{display:block;font-size:12mm;color:#DCEBFA;margin-top:3mm}
.pr em{font-style:normal;font-weight:800;font-size:38mm;white-space:nowrap}
"""
    strana("v1_zimska_kartice", telo, css)

# ================================================================ krug sa fotografijom i cenom u centru (bedž sa flajera)
def krug_foto(k, cx, cy, d, prsten="#1C5389", luk=True, uid=""):
    s = ST[k]; r = d / 2
    tekst = s["ime"].upper()
    luk_svg = ""
    if luk:
        rl = r - d * .092
        luk_svg = (f'<svg class="abs" style="left:0;top:0" width="{d}mm" height="{d}mm" viewBox="0 0 {d} {d}">'
                   f'<defs><path id="l{uid}{k}" d="M{r-rl:.1f},{r:.1f} A{rl:.1f},{rl:.1f} 0 0 1 {r+rl:.1f},{r:.1f}"/></defs>'
                   f'<text font-family="M" font-weight="800" font-size="{d*.066:.1f}" letter-spacing="{d*.01:.1f}" fill="#fff">'
                   f'<textPath href="#l{uid}{k}" startOffset="50%" text-anchor="middle">{tekst}</textPath></text></svg>')
    centar = (f'<div class="kc"><div class="kcn">{cena_html(s["cena"])}</div></div>' if s["cena"]
              else f'<div class="kc kci"><div class="kcime">{s["ime"]}</div></div>')
    return (f'<div class="abs kr" style="left:{cx-r}mm;top:{cy-r}mm;width:{d}mm;height:{d}mm;--d:{d}mm;--p:{prsten}">'
            f'<div class="ph krf" style="background-image:url({foto(k)});background-position:{s["poz"]}"></div>'
            f'<div class="krp"></div>{luk_svg}{centar}</div>')

def krug_tekst(naslov, opis, cena, cx, cy, d, prsten="#8B5017"):
    r = d / 2
    return (f'<div class="abs kt2" style="left:{cx-r}mm;top:{cy-r}mm;width:{d}mm;height:{d}mm;--d:{d}mm;--p:{prsten}">'
            f'<div class="t2n">{naslov}</div><div class="t2c">{cena_html(cena)}</div><div class="t2o">{opis}</div></div>')

KRUG_CSS = """
.kr{border-radius:50%;box-shadow:0 calc(var(--d)*.04) calc(var(--d)*.1) rgba(28,83,137,.35)}
.krf{position:absolute;inset:0;border-radius:50%}
.krp{position:absolute;inset:0;border-radius:50%;border:calc(var(--d)*.11) solid var(--p);box-shadow:inset 0 0 0 calc(var(--d)*.006) rgba(255,255,255,.7)}
.kr .kc{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);width:calc(var(--d)*.42);height:calc(var(--d)*.42);border-radius:50%;
 background:rgba(252,245,236,.94);display:flex;align-items:center;justify-content:center;box-shadow:0 calc(var(--d)*.015) calc(var(--d)*.05) rgba(0,0,0,.35);border:calc(var(--d)*.012) dashed var(--p)}
.kcn{font-weight:800;font-size:calc(var(--d)*.125);color:#1C5389;white-space:nowrap;line-height:1}
.kcn .din{display:block;text-align:center;font-size:.42em;margin:calc(var(--d)*.01) 0 0;color:var(--p)}
.kci{width:calc(var(--d)*.56)!important;height:calc(var(--d)*.56)!important}
.kcime{font-weight:800;font-size:calc(var(--d)*.085);text-align:center;line-height:1.05;color:#1C5389;padding:0 4%}
.kt2{border-radius:50%;background:#FCF5EC;border:calc(var(--d)*.06) solid var(--p);display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;
 box-shadow:0 calc(var(--d)*.04) calc(var(--d)*.1) rgba(28,83,137,.3),inset 0 0 0 calc(var(--d)*.03) #FCF5EC,inset 0 0 0 calc(var(--d)*.036) var(--p)}
.t2n{font-weight:800;font-size:calc(var(--d)*.078);letter-spacing:.04em;text-transform:uppercase;color:var(--p)}
.t2c{font-weight:800;font-size:calc(var(--d)*.16);line-height:1.05;color:#1C5389;white-space:nowrap}
.t2o{font-weight:700;font-size:calc(var(--d)*.06);color:#4C77A3;margin-top:calc(var(--d)*.02)}
"""

# ================================================================ V2  Krugovi u dva reda, cena u centru kruga
def v2():
    d = 250; xs = [600, 835, 1070, 1305]
    krugovi = (krug_foto("dorucak", xs[0], 205, d, "#1C5389", uid="a") + krug_foto("rucak", xs[1], 205, d, "#1C5389", uid="a")
               + krug_foto("vecera", xs[2], 205, d, "#1C5389", uid="a")
               + krug_tekst("Pansion", "doručak, ručak, večera", "4.095", xs[3], 205, d, "#63A3E0")
               + krug_foto("grill", xs[0], 545, d, "#8B5017", uid="a") + krug_foto("burger", xs[1], 545, d, "#1E7A3C", uid="a")
               + krug_foto("pinsa", xs[2], 545, d, "#A0641E", uid="a")
               + krug_tekst("Polupansion", "doručak, večera", "2.808", xs[3], 545, d, "#63A3E0"))
    telo = f'''<div class="abs" style="inset:0;{NEBO}"></div>{planine(visina=.5)}{sneg(9, 80, blok=[(440, 40, 1460, 700), (40, 180, 430, 620)])}
<img class="abs" src="{LOGO_T}" style="left:40mm;top:230mm;width:400mm">
<div class="abs" style="left:40mm;top:520mm;width:400mm;text-align:center;font-weight:800;font-size:24mm;line-height:1.2;color:#1C5389">Topla hrana na<br>vrhu Kopaonika</div>
<div class="abs" style="left:110mm;top:600mm;width:260mm;height:1.6mm;background:#63A3E0;border-radius:2mm"></div>
{krugovi}'''
    strana("v2_krugovi_cena_u_centru", telo, KRUG_CSS)

# ================================================================ V3  Krugovi oko logoa
def v3():
    cx, cy, rx, ry, d = W / 2, H / 2 + 5, 560, 268, 190
    red = ["rucak", "vecera", "pansion", "grill", "burger", "pinsa", "polupansion", "dorucak"]
    krugovi = ""
    for i, k in enumerate(red):
        a = math.radians(-90 + i * 45)
        x, y = cx + rx * math.cos(a), cy + ry * math.sin(a)
        boja = {"grill": "#8B5017", "burger": "#1E7A3C", "pinsa": "#A0641E"}.get(k, "#1C5389")
        if k == "pansion": krugovi += krug_tekst("Pansion", "doručak, ručak, večera", "4.095", x, y, d, "#63A3E0")
        elif k == "polupansion": krugovi += krug_tekst("Polupansion", "doručak, večera", "2.808", x, y, d, "#63A3E0")
        else: krugovi += krug_foto(k, x, y, d, boja, uid="b")
    telo = f'''<div class="abs" style="inset:0;{NEBO}"></div>{planine(visina=.45)}{sneg(13, 120, blok=[(140, 20, 1390, 780)])}
<svg class="abs" style="inset:0" width="{W}mm" height="{H}mm" viewBox="0 0 {W} {H}"><ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="none" stroke="#63A3E0" stroke-width="2.2" stroke-dasharray="2 10" stroke-linecap="round" opacity=".8"/></svg>
<div class="abs centar" style="left:{cx-215}mm;top:{cy-215}mm;width:430mm;height:430mm">
<img src="{LOGO_T}" style="width:330mm"><div class="cs">ŠVEDSKI STO · GRILL · BURGER · PINSA</div></div>
{krugovi}'''
    css = KRUG_CSS + """
.centar{border-radius:50%;background:radial-gradient(circle,#fff 0%,#fff 58%,rgba(255,255,255,.0) 72%);display:flex;flex-direction:column;align-items:center;justify-content:center}
.cs{font-weight:800;font-size:11.5mm;letter-spacing:.16em;color:#8B5017;margin-top:6mm}
"""
    strana("v3_krugovi_oko_logoa", telo, css)

# ================================================================ V4  Planinska noć (tamna, zlatna)
def v4():
    redovi = ""
    for k in ["dorucak", "rucak", "vecera"]:
        s = ST[k]; redovi += f'<div class="r"><b>{s["ime"]}</b><i></i><em>{cena_html(s["cena"])}</em></div>'
    for a, b, c in PANS:
        redovi += f'<div class="r"><b>{a}<small>{b}</small></b><i></i><em>{cena_html(c)}</em></div>'
    ploce = ""
    for k, (x, y, w, h) in {"grill": (760, 40, 420, 470), "burger": (1200, 40, 290, 470), "pinsa": (760, 530, 360, 230),
                            "dorucak": (1140, 530, 350, 230)}.items():
        s = ST[k]
        tag = (f'<div class="tag"><span>{s["ime"]}</span>{"<b>"+cena_html(s["cena"])+"</b>" if s["cena"] and k=="grill" else ""}</div>'
               if k != "dorucak" else '<div class="tag"><span>Švedski sto</span></div>')
        ploce += (f'<div class="abs pl" style="left:{x}mm;top:{y}mm;width:{w}mm;height:{h}mm">'
                  f'<div class="ph" style="position:absolute;inset:0;background-image:url({foto(k)});background-position:{s["poz"]}"></div>{tag}</div>')
    telo = f'''<div class="abs" style="inset:0;background:linear-gradient(160deg,#0E2236 0%,#132F4E 60%,#0E2236 100%)"></div>
<div class="abs ph" style="inset:0;background-image:url({IMG}/hero_noc.jpg);background-position:center 40%;opacity:.22"></div>
{sneg(21, 90, blok=[(740, 20, 1510, 780), (40, 30, 700, 770)], boja="#FBF4EA", senka="#000000", min_s=6, max_s=18)}
<img class="abs" src="{LOGO_W}" style="left:60mm;top:40mm;width:330mm">
<div class="abs kick" style="left:420mm;top:120mm">SUNČANI VRHOVI · KOPAONIK</div>
<div class="abs" style="left:420mm;top:150mm;width:300mm;font-weight:800;font-size:31mm;line-height:1.08;color:#FBF4EA">Topla hrana na vrhu Kopaonika</div>
<div class="abs lista" style="left:60mm;top:300mm;width:640mm"><div class="lk">ŠVEDSKI STO</div>{redovi}</div>
{ploce}'''
    css = """
.kick{font-weight:800;font-size:11mm;letter-spacing:.26em;color:#F1D29F}
.lista .lk{font-weight:800;font-size:13mm;letter-spacing:.3em;color:#D9A85B;margin-bottom:6mm}
.r{display:flex;align-items:baseline;gap:8mm;padding:9.5mm 0;border-bottom:.7mm solid rgba(241,210,159,.22)}
.r b{font-weight:700;font-size:31mm;color:#FBF4EA;line-height:1}.r b small{font-weight:500;font-size:12mm;color:#AFC3D8;margin-left:6mm}
.r i{flex:1;border-bottom:1mm dotted rgba(241,210,159,.35)}
.r em{font-style:normal;font-weight:800;font-size:36mm;color:#F1D29F;white-space:nowrap}
.pl{border-radius:16mm;overflow:hidden;border:1mm solid rgba(241,210,159,.4);box-shadow:0 10mm 30mm rgba(0,0,0,.5)}
.tag{position:absolute;left:0;right:0;bottom:0;padding:30mm 18mm 14mm;background:linear-gradient(180deg,rgba(14,34,54,0),rgba(14,34,54,.92));display:flex;align-items:flex-end;justify-content:space-between}
.tag span{font-weight:800;font-size:28mm;color:#FBF4EA;line-height:1}
.tag b{font-weight:800;font-size:40mm;color:#0E2236;background:#D9A85B;padding:4mm 12mm;border-radius:10mm;white-space:nowrap}
"""
    strana("v4_planinska_noc", telo, css)

# ================================================================ V5  Tabla u kolonama (čitljivo iz daljine)
def v5():
    kol = ""
    red = ["dorucak", "rucak", "vecera", "grill", "burger", "pinsa"]
    x0, kw, g = 40, 230, 20
    for i, k in enumerate(red):
        s = ST[k]; x = x0 + i * (kw + g)
        cena = f'<div class="c">{cena_html(s["cena"])}</div>' if s["cena"] else '<div class="c c0">&nbsp;</div>'
        pod = s["pod"] or {"grill": "&nbsp;", "burger": "FOOT OG", "pinsa": "Kopaonik"}[k]
        kol += (f'<div class="abs kol" style="left:{x}mm;top:170mm;width:{kw}mm;height:520mm">'
                f'<div class="ph f" style="background-image:url({foto(k)});background-position:{s["poz"]}"></div>'
                f'<div class="t"><div class="p">{pod}</div><div class="n">{s["ime"]}</div>{cena}</div></div>')
    telo = f'''<div class="abs" style="inset:0;{NEBO}"></div>{sneg(31, 60, blok=[(20, 160, 1510, 700), (40, 10, 560, 160)])}
<img class="abs" src="{LOGO_T}" style="left:40mm;top:14mm;width:225mm">
<div class="abs" style="left:300mm;top:52mm;font-weight:800;font-size:50mm;line-height:1;color:#1C5389">Topla hrana na vrhu Kopaonika</div>
<div class="abs" style="left:303mm;top:115mm;font-weight:700;font-size:15mm;letter-spacing:.26em;color:#63A3E0">ŠVEDSKI STO · GRILL · BURGER · PINSA</div>
{kol}
<div class="abs dno" style="left:0;right:0;top:710mm;height:90mm">
<span>Pansion <b>{cena_html("4.095")}</b><small>doručak, ručak, večera</small></span><i></i>
<span>Polupansion <b>{cena_html("2.808")}</b><small>doručak, večera</small></span></div>'''
    css = """
.kol{background:#fff;border-radius:18mm;overflow:hidden;box-shadow:0 8mm 20mm rgba(28,83,137,.2);display:flex;flex-direction:column}
.kol .f{flex:1}
.kol .t{height:190mm;padding:16mm 14mm 0;text-align:center}
.kol .p{font-weight:700;font-size:11mm;letter-spacing:.2em;text-transform:uppercase;color:#63A3E0}
.kol .n{font-weight:800;font-size:31mm;line-height:1.05;margin-top:5mm;white-space:nowrap}
.kol .c{margin:14mm auto 0;display:inline-block;background:#1C5389;color:#fff;font-weight:800;font-size:38mm;padding:5mm 14mm;border-radius:40mm;white-space:nowrap}
.kol .c0{background:none}
.dno{background:#1C5389;color:#fff;display:flex;align-items:center;justify-content:center;gap:40mm;font-weight:800;font-size:28mm}
.dno b{margin-left:8mm;color:#fff}.dno small{font-weight:500;font-size:13mm;color:#A9D0F5;margin-left:8mm}
.dno i{width:1mm;height:50mm;background:rgba(169,208,245,.5)}
"""
    strana("v5_tabla_kolone", telo, css)

# ================================================================ V6  Bedževi sa flajera + cenovnik
def v6():
    import sys
    sys.path.insert(0, str(KOREN / "alati"))
    from bedzevi import BEDZ
    bedz = BEDZ["sv"].replace('href="/assets/img/', f'href="{IMG}/'), BEDZ["gp"].replace('href="/assets/img/', f'href="{IMG}/')
    redovi = ""
    for k in ["dorucak", "rucak", "vecera"]:
        s = ST[k]; redovi += f'<div class="r"><b>{s["ime"]}</b><i></i><em>{cena_html(s["cena"])}</em></div>'
    redovi += '<div class="sep"></div>'
    for a, b, c in PANS:
        redovi += f'<div class="r"><b>{a}<small>{b}</small></b><i></i><em>{cena_html(c)}</em></div>'
    redovi += f'<div class="k" style="margin-top:16mm">GRILL</div><div class="r"><b>Grill pile</b><i></i><em>{cena_html("3.500")}</em></div>'
    telo = f'''<div class="abs" style="inset:0;{NEBO}"></div>{sneg(5, 110, blok=[(30, 20, 1500, 780)])}
<img class="abs" src="{LOGO_T}" style="left:50mm;top:40mm;width:440mm">
<div class="abs b" style="left:60mm;top:390mm;width:190mm">{bedz[0]}</div>
<div class="abs b" style="left:290mm;top:390mm;width:190mm">{bedz[1]}</div>
<div class="abs bt" style="left:60mm;top:592mm;width:190mm">ŠVEDSKI STO</div>
<div class="abs bt" style="left:290mm;top:592mm;width:190mm">GRILL PILE</div>
<div class="abs" style="left:560mm;top:40mm;width:520mm;height:720mm;background:#fff;border-radius:26mm;box-shadow:0 10mm 30mm rgba(28,83,137,.16);padding:34mm 40mm">
<div class="h">CENOVNIK</div><div class="hl" style="margin-bottom:16mm"></div><div class="k">ŠVEDSKI STO</div>{redovi}</div>
<div class="abs ph tile" style="left:1120mm;top:40mm;width:370mm;height:350mm;background-image:url({foto("burger")});background-position:50% 45%"><div class="fog"><div class="fogT" style="font-size:46mm">FOOT OG</div><div class="fogS" style="font-size:15mm;margin-top:5mm">BURGER</div></div></div>
<div class="abs ph tile" style="left:1120mm;top:410mm;width:370mm;height:350mm;background-image:url({foto("pinsa")})"><img src="{PINSA}" style="position:absolute;left:50%;bottom:18mm;transform:translateX(-50%);width:150mm"></div>'''
    css = """
.b svg{width:100%;height:auto}
.bt{text-align:center;font-weight:800;font-size:17mm;letter-spacing:.08em;line-height:1.2}.bt span{display:block;font-size:28mm;letter-spacing:0;margin-top:3mm}
.h{text-align:center;font-weight:800;font-size:34mm;letter-spacing:.24em}
.hl{width:70mm;height:2.2mm;border-radius:2mm;background:#63A3E0;margin:10mm auto 24mm}
.k{font-weight:800;font-size:14mm;letter-spacing:.24em;color:#63A3E0;margin-bottom:6mm}
.r{display:flex;align-items:baseline;gap:8mm;padding:9mm 0}
.r b{font-weight:800;font-size:31mm;line-height:1}.r b small{display:block;font-weight:500;font-size:12mm;color:#4C77A3;margin-top:4mm}
.r i{flex:1;border-bottom:1mm dotted #A9CBEE;transform:translateY(-3mm)}
.r em{font-style:normal;font-weight:800;font-size:38mm;white-space:nowrap}
.sep{height:.8mm;background:#D9E8F7;margin:6mm 0}
.tile{border-radius:24mm;overflow:hidden;box-shadow:0 10mm 30mm rgba(28,83,137,.22)}
.tile .fog{position:absolute;left:0;right:0;bottom:0;padding:22mm 0 16mm;background:linear-gradient(180deg,rgba(252,245,236,0),rgba(252,245,236,.95) 45%);display:flex;flex-direction:column;align-items:center}
"""
    strana("v6_bedzevi_cenovnik", telo, css)

if __name__ == "__main__":
    for f in (v1, v2, v3, v4, v5, v6):
        f()
