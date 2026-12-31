#!/usr/bin/env python3
"""Pravi HTML strane sajta u public/ iz jednog šablona (prema prototipu A/B).

Pokretanje iz korena repoa:   python3 alati/strane.py

- Zaglavlje, podnožje, „Pozovi“ dugme i traka su ovde na jednom mestu.
- Tekstovi: public/assets/js/recnik.js (u HTML ide srpski, sajt.js menja jezik).
- Cene i podaci: public/assets/js/podaci.js.
- Jedan HTML služi obe teme (svetla i tamna). Boje tema su CSS promenljive
  na vrhu public/assets/css/sajt.css.
- Uvodni let: kadrovi drona su u public/assets/let/ (m = uspravno, d = položeno).
Gotove strane se čuvaju u repou, pa Cloudflare Pages ne mora ništa da gradi.
"""
import hashlib, json, re, html, pathlib, sys
from urllib.parse import quote

KOREN = pathlib.Path(__file__).resolve().parent.parent
PUB = KOREN / "public"
sys.path.insert(0, str(KOREN / "alati"))
from bedzevi import BEDZ

def ucitaj_js(ime, promenljiva):
    txt = (PUB / "assets/js" / ime).read_text(encoding="utf-8")
    txt = re.sub(r"/\*.*?\*/", "", txt, flags=re.S)
    return json.loads(txt.split(f"window.{promenljiva}=", 1)[1].strip().rstrip(";"))

T = ucitaj_js("recnik.js", "RECNIK")
P = ucitaj_js("podaci.js", "PODACI")
e = html.escape

def t(k, tag="span", attrs=""):
    return f'<{tag} data-i="{k}"{attrs}>{e(T[k][0])}</{tag}>'
def tx(k):
    return e(T[k][0])

TEL, TEL_LINK, IG, IG_IME = P["telefon"], P["telefonLink"], P["instagram"], P["instagramIme"]
SATI = f'{P["radnoVreme"]["od"]}–{P["radnoVreme"]["do"]}h'
UPIT = P["mapa"]["upit"]
GMAPS_EMBED = "https://maps.google.com/maps?q=" + quote(UPIT) + "&amp;z=16&amp;output=embed"
GMAPS_NAV = e(P["mapa"]["googleLink"] or ("https://www.google.com/maps/dir/?api=1&destination=" + quote(UPIT)))
NAV_ATR = f'href="{GMAPS_NAV}" target="_blank" rel="noopener"'

# ---------- ikone (iz prototipa) ----------
ICON = {
 'x': '<svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" aria-hidden="true"><path d="M5 5l14 14M19 5 5 19"/></svg>',
 'down': '<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 4v15m-6-6 6 6 6-6"/></svg>',
 'kvaka': '<svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 13l5 5L20 7"/></svg>',
 'phone': '<svg viewBox="0 0 24 24" width="18" height="18" fill="currentColor" aria-hidden="true"><path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.1.4 2.3.6 3.6.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1A17 17 0 0 1 3 4c0-.6.4-1 1-1h3.5c.6 0 1 .4 1 1 0 1.3.2 2.5.6 3.6.1.3 0 .7-.2 1z"/></svg>',
 'pin': '<svg viewBox="0 0 24 24" width="18" height="18" fill="currentColor" aria-hidden="true"><path d="M12 2a7 7 0 0 0-7 7c0 5.2 7 13 7 13s7-7.8 7-13a7 7 0 0 0-7-7zm0 9.5A2.5 2.5 0 1 1 12 6.5a2.5 2.5 0 0 1 0 5z"/></svg>',
 'menu': '<svg viewBox="0 0 24 24" width="18" height="18" fill="currentColor" aria-hidden="true"><path d="M8.1 13.3 10.9 10.5 3.9 3.5a4 4 0 0 0 0 5.7zm6.8-1.8c1.5.7 3.7.2 5.3-1.4 1.9-1.9 2.3-4.7.8-6.1-1.4-1.5-4.2-1.1-6.1.8-1.6 1.6-2.1 3.8-1.4 5.3L3.7 19.9l1.4 1.4 6.9-6.9 6.9 6.9 1.4-1.4-6.9-6.9z"/></svg>',
 'truck': '<svg viewBox="0 0 24 24" width="18" height="18" fill="currentColor" aria-hidden="true"><path d="M20 8h-3V4H3a2 2 0 0 0-2 2v11h2a3 3 0 0 0 6 0h6a3 3 0 0 0 6 0h2v-5zm-.5 1.5 2 2.5H17V9.5zM6 18.5a1.5 1.5 0 1 1 0-3 1.5 1.5 0 0 1 0 3zm12 0a1.5 1.5 0 1 1 0-3 1.5 1.5 0 0 1 0 3z"/></svg>',
 'cube': '<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round" aria-hidden="true"><path d="M12 2 3 7v10l9 5 9-5V7z"/><path d="m3 7 9 5 9-5M12 12v10"/></svg>',
 'ig': '<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1" fill="currentColor"/></svg>',
 'cam': '<svg viewBox="0 0 24 24" width="30" height="30" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><path d="M4 7h3l2-3h6l2 3h3a1 1 0 0 1 1 1v11a1 1 0 0 1-1 1H4a1 1 0 0 1-1-1V8a1 1 0 0 1 1-1z"/><circle cx="12" cy="13" r="4"/></svg>',
 'arrow': '<svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" aria-hidden="true"><path d="M5 12h14m-6-6 6 6-6 6"/></svg>',
 'plate': '<svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M4 18h16M5 18a7 7 0 0 1 14 0M12 8V6m-1.5 0h3"/></svg>',
}
FOG = '<div class="fog"><div class="fogT">FOOT OG</div><div class="fogS">BURGER</div></div>'
LANG = (f'<div class="lang" role="group" aria-label="{tx("lang_label")}" data-i-aria="lang_label">'
        '<button type="button" data-l="sr" aria-pressed="true">SR</button>'
        '<button type="button" data-l="en" aria-pressed="false">EN</button>'
        '<button type="button" data-l="ro" aria-pressed="false">RO</button></div>')
NAV = [("/", "nav_home", "pocetna"), ("/meni/", "nav_menu", "meni"), ("/galerija/", "nav_gal", "galerija"),
       ("/lokacija/", "nav_loc", "lokacija"), ("/kontakt/", "nav_contact", "kontakt")]
ALT = "Salaš Ekspres · Food Market"

def logo(klasa, lazy=False):
    """Svetla tema: plavo-braon logo, tamna: krem-beli. Pregledač učitava samo jedan."""
    ld = ' loading="lazy"' if lazy else ''
    return (f'<picture><source srcset="/assets/img/salas_w.svg" media="(prefers-color-scheme: dark)">'
            f'<img class="{klasa}" src="/assets/img/salas_t.svg" alt="{ALT}" width="1190" height="765"{ld}></picture>')

DIM = {"dorucak": (1600, 1127), "rucak": (1600, 1134), "vecera": (1600, 1129), "pansion_tanjiri": (1600, 885),
       "lokal_sala": (1600, 1183), "lokal_sto_i_klupa": (1600, 2039), "svedski_sto_linija": (1600, 2133)}
def foto(ime, opis, sizes="(min-width:900px) 50vw, 100vw", lazy=True):
    w, h = DIM[ime]
    return (f'<img src="/assets/foto/{ime}_800.webp" srcset="/assets/foto/{ime}_800.webp 800w, /assets/foto/{ime}_1600.webp 1600w" '
            f'sizes="{sizes}" alt="{tx(opis)}" data-i-alt="{opis}" width="{w}" height="{h}"{" loading=lazy" if lazy else ""} decoding="async">')

def cena(s):
    """Broj, raspon ili ✓ (kad stavka nema cenu)."""
    f = lambda n: f"{n:,}".replace(",", ".")
    c = s["cena"]
    if c is None:
        return f'<em class="cena ima">{ICON["kvaka"]}</em>'
    broj = f"{f(c[0])}–{f(c[1])}" if isinstance(c, list) else f(c)
    return f'<em class="cena">{broj}<span>{s["val"]}</span></em>'

def table():
    """Tri „ledene table“: isti izgled kao štampani švedski sto."""
    out = ""
    for s in P["svedskiSto"]:
        out += (f'<article class="tabla otkrij" data-stavka="{s["id"]}"><div class="slika">{foto(s["foto"], "f_" + s["id"])}</div>'
                f'<div class="traka"><b>{e(s["naziv"][0])}</b>{cena(s)}</div></article>')
    return f'<div class="table">{out}</div>'

def pansion():
    izbor = ""
    for n, s in enumerate(P["pansion"]):
        izbor += (f'<label class="izbor" data-stavka="{s["id"]}"><input type="radio" name="pansion" value="{s["id"]}"{" checked" if n == 0 else ""}>'
                  f'<span class="ime"><b>{e(s["naziv"][0])}</b><small>{e(s["opis"][0])}</small></span>{cena(s)}</label>')
    def brojac(ime, kljuc, vr):
        return (f'<div class="brojac" data-brojac="{ime}"><span data-i="{kljuc}" id="l-{ime}">{tx(kljuc)}</span>'
                f'<div><button type="button" data-k="-1" aria-label="{tx("manje")}" data-i-aria="manje">−</button>'
                f'<output aria-labelledby="l-{ime}">{vr}</output>'
                f'<button type="button" data-k="1" aria-label="{tx("vise")}" data-i-aria="vise">+</button></div></div>')
    d = P["pansionNajmanjeDana"]
    uk = P["pansion"][0]["cena"] * 2 * d
    return f"""<div class="pansion otkrij" id="pansion"><div class="pan-t">{t("pan_t", "h2", ' class="D"')}{t("pan_s", "p")}
<fieldset><legend class="skriveno">{tx("pan_t")}</legend>{izbor}</fieldset></div>
<div class="racun"><div class="brojaci">{brojac("osobe", "pan_os", 2)}{brojac("dani", "pan_dn", d)}</div>
<div class="ukupno"><small><span data-pan-formula>{P["pansion"][0]["cena"]} € × 2 × {d}</span></small><div aria-live="polite"><span data-i="pan_uk">{tx("pan_uk")}</span> <strong><span data-pan-ukupno>{uk}</span> €</strong></div></div>
<a class="btn p" href="{TEL_LINK}">{ICON["phone"]}{t("pan_zovi")}</a>
<p class="sitno">{t("pan_po")}. {t("pan_min")}</p></div></div>"""

SLIKE = {"gp": BEDZ["gp"], "pek": BEDZ["pek"], "sv": BEDZ["sv"], "fog": FOG}
def znak(s):
    """Bedž sa flajera ili logo partnera."""
    return SLIKE.get(s) or f'<img src="/assets/img/{s}.webp" alt="" loading="lazy" width="260" height="260">'

def zaglavlje(aktivna):
    dk = "".join(f'<a href="{h}"{" aria-current=page" if s == aktivna else ""}>{t(k)}</a>' for h, k, s in NAV)
    return f"""<header class="top"><div class="wrap">
<a class="znak" href="/" aria-label="{ALT}">{logo("mini")}<img class="mini beli" src="/assets/img/salas_w.svg" alt="" width="1190" height="765"></a>
<nav class="dk" aria-label="Glavni meni">{dk}</nav>
<div class="desno">{LANG}<button type="button" class="otvori" aria-expanded="false" aria-controls="fioka" aria-label="{tx("nav_open")}" data-i-aria="nav_open"><i></i><i></i></button></div></div></header>
<div class="fioka" id="fioka" hidden><nav aria-label="Meni za telefon">{dk}</nav><a class="fioka-tel" href="{TEL_LINK}">{TEL}</a></div>"""

PLANINE = ('<svg class="planine" viewBox="0 0 1440 220" preserveAspectRatio="none" aria-hidden="true">'
           '<path class="p1" d="M0 220V120L170 40l150 70 190-92 180 96 170-70 210 84 160-88 210 78v102z"/>'
           '<path class="p2" d="M0 220v-62l230-70 210 62 220-78 240 74 200-60 340 76v58z"/>'
           '<path class="p3" d="M0 220v-24l300-32 330 28 360-34 450 34v28z"/></svg>')

def podnozje():
    return f"""<footer class="dno">{PLANINE}<div class="wrap fgrid">
<div><img class="logo" src="/assets/img/salas_w.svg" alt="{ALT}" width="1190" height="765" loading="lazy">{t("about_s", "p")}</div>
<div><p>{e(P["adresa"])}<br>{e(P["mesto"])}</p></div>
<div><a class="ftel D" href="{TEL_LINK}">{TEL}</a><a class="ig" href="{IG}" target="_blank" rel="noopener">{ICON["ig"]}{IG_IME}</a></div>
</div><div class="wrap"><small>© <span data-godina>2026</span> Salaš Ekspres · {t("rights")}</small></div></footer>
<nav class="bar" aria-label="Brze akcije"><a class="g" href="{TEL_LINK}">{ICON["phone"]}{t("bb_call")}</a><a href="/kontakt/#dostava">{ICON["truck"]}{t("bb_del")}</a><a href="/lokacija/">{ICON["pin"]}{t("bb_map")}</a></nav>"""

def ver(put):
    """Adresa sa oznakom verzije, da pregledač posle izmene ne koristi stari fajl."""
    return f"{put}?v={hashlib.md5((PUB / put[1:]).read_bytes()).hexdigest()[:8]}"

def strana(putanja, aktivna, naslov, telo, glava=""):
    klasa = ' class="pocetna"' if aktivna == "pocetna" else ""
    s = f"""<!DOCTYPE html>
<html lang="sr-Latn">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{tx(naslov)}</title>
<meta name="description" content="{tx("meta_desc")}">
<meta name="color-scheme" content="light dark">
<meta name="theme-color" content="#EEF6FE" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#0E2236" media="(prefers-color-scheme: dark)">
<meta property="og:title" content="{ALT}">
<meta property="og:description" content="{tx("meta_desc")}">
<meta property="og:image" content="{ADRESA_SAJTA}/assets/img/deli.jpg">
<meta property="og:type" content="website">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/assets/img/salas_t.svg" type="image/svg+xml">
<link rel="preload" href="/assets/fonts/oswald-latin-700-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/oswald-latin-ext-700-normal.woff2" as="font" type="font/woff2" crossorigin>
{glava}<link rel="stylesheet" href="{ver("/assets/css/sajt.css")}">
<script>document.documentElement.classList.add('js');try{{if(!sessionStorage.getItem('intro')&&!matchMedia('(prefers-reduced-motion: reduce)').matches)document.documentElement.classList.add('intro')}}catch(e){{}}</script>
</head>
<body{klasa} data-naslov="{naslov}">
{zaglavlje(aktivna)}
<main>
{telo}
</main>
{podnozje()}
<script src="{ver("/assets/js/recnik.js")}"></script>
<script src="{ver("/assets/js/podaci.js")}"></script>
<script src="{ver("/assets/js/sajt.js")}"></script>
</body>
</html>
"""
    f = PUB / putanja
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(s, encoding="utf-8")
    print("napravljeno:", f.relative_to(KOREN))

ADRESA_SAJTA = "https://salas-ekspres-pregled.netlify.app"  # promeniti kad se kupi domen

def dostava():
    return f"""<section class="dostava" id="dostava"><canvas id="sn2" aria-hidden="true"></canvas><div class="wrap">
<div class="dos-t">{t("deliv_t", "h2", ' class="D"')}{t("deliv_s", "p")}</div>
<a class="tel-veliki D" href="{TEL_LINK}">{ICON["phone"]}<span>{TEL}</span></a>
<ol class="koraci"><li>{t("st1")}</li><li>{t("st2")}</li><li>{t("st3")}</li></ol>
{t("deliv_c", "p", ' class="sitno"')}</div></section>"""

def plocica(ime, opis, klasa="", sizes="(min-width:900px) 33vw, 50vw"):
    return (f'<button type="button" class="plocica otkrij {klasa}" data-velika="/assets/foto/{ime}_1600.webp" aria-label="{tx(opis)}" data-i-aria="{opis}">'
            f'{foto(ime, opis, sizes)}</button>')
EDIT = ('<div class="plocica edit otkrij"><video data-petlja muted loop playsinline preload="none" poster="/assets/video/edit.webp" width="720" height="1280" aria-hidden="true">'
        '<source src="/assets/video/edit.mp4" type="video/mp4"></video></div>')
UVECANO = f'<dialog class="uvecano"><button type="button" aria-label="{tx("nav_close")}" data-i-aria="nav_close">{ICON["x"]}</button><img alt=""></dialog>'

# ================================================================ POČETNA
gondole = "".join(
    f'<li class="gondola" data-stavka="{s["id"]}"><div class="visi"><div class="kabina k-{s["slika"]}">{znak(s["slika"])}</div>'
    f'<div class="nat"><b>{e(s["naziv"][0])}</b><small>{e(s["opis"][0])}</small>{cena(s) if s["cena"] else ""}</div></div></li>'
    for s in P["ponuda"])

pocetna = f"""
<div class="let" id="let"><div class="kadar">
<picture class="start"><source media="(min-aspect-ratio:1/1)" srcset="/assets/let/start_d.webp"><img src="/assets/let/start_m.webp" alt="{tx("gal_dron")}" data-i-alt="gal_dron" width="1080" height="1920" fetchpriority="high"></picture>
<canvas id="dron" aria-hidden="true"></canvas><div class="noc"></div><div class="magla"></div><canvas id="sn" aria-hidden="true"></canvas>
<div class="uvod wrap"><div class="logo">{logo("")}</div>
{t("hero_t", "h1", ' class="D"')}{t("hero_s", "p")}
<div class="cta"><a class="btn p" href="#cene">{ICON["menu"]}{t("btn_prices")}</a><a class="btn o" href="{TEL_LINK}">{ICON["phone"]}{TEL}</a></div></div>
<div class="hint">{t("let_hint")}{ICON["down"]}</div>
{t("let_1", "p", ' class="rec D" data-od=".16" data-do=".36"')}{t("let_2", "p", ' class="rec D" data-od=".42" data-do=".64"')}
<div class="pin" id="pin"><svg viewBox="0 0 60 78" aria-hidden="true"><path class="telo" d="M30 2C14.500 2 2 14.400 2 29.700 2 50 30 76 30 76s28-26 28-46.300C58 14.400 45.500 2 30 2z"/><path class="kuca" d="M30 15 14 28h4v14h9v-9h6v9h9V28h4z"/></svg><div class="pin-t"><b class="D" data-i="here">{tx("here")}</b><span data-i="let_uz">{tx("let_uz")}</span></div></div>
<div class="prsten" id="prsten"></div>
<div class="unutra" id="unutra"><picture><source media="(min-aspect-ratio:1/1)" srcset="/assets/foto/lokal_sala_1600.webp"><img src="/assets/foto/lokal_sto_i_klupa_1600.webp" alt="{tx("f_sala")}" data-i-alt="f_sala" width="1600" height="2039" loading="lazy" decoding="async"></picture>
<div class="unutra-t">{t("let_in", "p", ' class="D"')}<div class="cta"><a class="btn p" href="#cene">{ICON["menu"]}{t("btn_prices")}</a><a class="btn o" {NAV_ATR}>{ICON["pin"]}{t("btn_nav")}</a></div></div></div>
</div></div>

<section id="cene"><div class="wrap"><div class="st">{t("price_k", "h2", ' class="TT"')}{t("price_s", "p")}</div>
{table()}
{pansion()}
</div></section>

<section class="zicara" id="ponuda">{PLANINE}<div class="wrap"><div class="st levo">{t("zic_t", "h2", ' class="D"')}{t("zic_s", "p")}</div></div>
<div class="staza" tabindex="0" role="region" aria-label="{tx("zic_t")}" data-i-aria="zic_t"><ul>{gondole}</ul></div>
<div class="wrap"><a class="btn o" href="/meni/">{t("full_menu")} {ICON["arrow"]}</a></div></section>

{dostava()}

<section id="kako-do-nas"><div class="wrap"><div class="mapa otkrij"><a class="mapa-s" href="/mapa-3d/" aria-label="{tx("btn_3d")}" data-i-aria="btn_3d"></a>
<div class="mapa-t">{t("loc_t", "h2", ' class="D"')}{t("loc_s", "p")}
<div class="cta"><a class="btn p" {NAV_ATR}>{ICON["pin"]}{t("btn_nav")}</a><a class="btn o" href="/mapa-3d/">{ICON["cube"]}{t("btn_3d")}</a></div></div></div></div></section>

<section id="galerija"><div class="wrap"><div class="st levo">{t("gal_t", "h2", ' class="D"')}</div>
<div class="mozaik">{EDIT}{plocica("svedski_sto_linija", "f_linija", "vis")}{plocica("lokal_sala", "f_sala")}{plocica("dorucak", "f_dorucak")}{plocica("pansion_tanjiri", "f_tanjiri", "sir")}</div>
<div class="cta levo"><a class="btn o" href="/galerija/">{t("gal_all")} {ICON["arrow"]}</a><a class="btn o" href="{IG}" target="_blank" rel="noopener">{ICON["ig"]}{IG_IME}</a></div></div></section>
{UVECANO}
"""
strana("index.html", "pocetna", "meta_home", pocetna,
       '<link rel="preload" href="/assets/let/start_m.webp" as="image" media="(max-aspect-ratio:999/1000)" fetchpriority="high">\n'
       '<link rel="preload" href="/assets/let/start_d.webp" as="image" media="(min-aspect-ratio:1/1)" fetchpriority="high">\n')

# ================================================================ MENI
redovi = "".join(f'<li class="red" data-stavka="{s["id"]}"><span><b>{e(s["naziv"][0])}</b><small>{e(s["opis"][0])}</small></span><i></i>{cena(s)}</li>' for s in P["ponuda"])
meni = f"""
<section class="strana"><div class="wrap"><div class="st">{t("price_k", "h1", ' class="TT"')}{t("price_s", "p")}</div>
{table()}
{pansion()}
<div class="ostalo">{t("ostalo", "h2", ' class="D"')}<ul>{redovi}</ul></div>
</div></section>
{dostava()}
"""
strana("meni/index.html", "meni", "meta_menu", meni)

# ================================================================ GALERIJA
galerija = f"""
<section class="strana"><div class="wrap"><div class="st levo">{t("gal_t", "h1", ' class="D"')}</div>
<div class="mozaik cela">{EDIT}{plocica("svedski_sto_linija", "f_linija", "vis")}{plocica("lokal_sala", "f_sala")}{plocica("dorucak", "f_dorucak")}{plocica("pansion_tanjiri", "f_tanjiri", "sir")}{plocica("lokal_sto_i_klupa", "f_sto", "vis")}{plocica("rucak", "f_rucak", "sir-d")}{plocica("vecera", "f_vecera", "sir-d")}
<figure class="plocica dron otkrij"><video controls playsinline preload="none" poster="/assets/let/start_m.webp" width="720" height="1280" aria-label="{tx("gal_dron")}" data-i-aria="gal_dron"><source src="/assets/video/dron.mp4" type="video/mp4"></video></figure></div>
<div class="cta levo"><a class="btn o" href="{IG}" target="_blank" rel="noopener">{ICON["ig"]}{t("follow")}</a></div></div></section>
{UVECANO}
"""
strana("galerija/index.html", "galerija", "meta_gal", galerija)

# ================================================================ LOKACIJA
lokacija = f"""
<section class="strana"><div class="wrap">
<div class="st levo">{t("loc_t", "h1", ' class="D"')}{t("loc_s", "p")}</div>
<div class="cta levo"><a class="btn p" {NAV_ATR}>{ICON["pin"]}{t("btn_nav")}</a><a class="btn o" href="{TEL_LINK}">{ICON["phone"]}{TEL}</a></div>

<div class="blok" id="mapa-3d">{t("3d_t", "h2", ' class="D"')}
<div class="okvir"><div class="pokreni"><button type="button" class="btn p" data-ucitaj-3d>{ICON["cube"]}{t("btn_3d")}</button>{t("3d_lazy", "p")}</div></div>
<div class="cta levo"><a class="btn o" href="/mapa-3d/">{t("3d_full")} {ICON["arrow"]}</a></div></div>

<div class="dve"><div class="blok">{t("gmaps", "h2", ' class="D"')}
<div class="okvir vis"><iframe src="{GMAPS_EMBED}" title="Google Maps" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe></div></div>
<div class="blok">{t("here", "h2", ' class="D"')}
<div class="okvir vis"><img src="/assets/img/mapa_flajer.jpg" alt="Mapa: Salaš Ekspres, Konaci, Kopaonik" width="1000" height="1208" loading="lazy"></div></div></div>
</div></section>
"""
strana("lokacija/index.html", "lokacija", "meta_loc", lokacija)

# ================================================================ KONTAKT / DOSTAVA
SATI_KARTICA = f'<div class="kartica">{t("hours", "h2")}<p class="velik D" data-sati>{SATI}</p></div>' if P["radnoVreme"]["potvrdjeno"] else ""
kontakt = f"""
<section class="strana"><div class="wrap"><div class="st levo">{t("contact_t", "h1", ' class="D"')}</div>
<div class="kgrid">
<div class="kartica">{t("phone", "h2")}<a class="velik D" href="{TEL_LINK}">{TEL}</a></div>{SATI_KARTICA}
<div class="kartica">{t("address", "h2")}<p>{e(P["adresa"])}<br>{e(P["mesto"])}</p><a class="veza" href="/lokacija/">{t("btn_way")} {ICON["arrow"]}</a></div>
<div class="kartica">{t("follow", "h2")}<a class="veza" href="{IG}" target="_blank" rel="noopener">{ICON["ig"]}{IG_IME}</a></div>
</div></div></section>
{dostava()}
"""
strana("kontakt/index.html", "kontakt", "meta_contact", kontakt)

# ================================================================ 404
strana("404.html", "", "meta_404", f"""
<section class="strana e404"><div class="wrap"><div class="st">{t("e404_t", "h1", ' class="D"')}</div>
<div class="cta"><a class="btn p" href="/">{t("e404_b")}</a></div></div></section>
""")
