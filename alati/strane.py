#!/usr/bin/env python3
"""Pravi HTML strane sajta u public/ iz jednog šablona (prema prototipu A/B).

Pokretanje iz korena repoa:   python3 alati/strane.py

- Zaglavlje, podnožje, „Pozovi“ dugme i traka su ovde na jednom mestu.
- Tekstovi: public/assets/js/recnik.js (u HTML ide srpski, sajt.js menja jezik).
- Cene i podaci: public/assets/js/podaci.js.
- Jedan HTML služi obe teme; delovi samo za temu A imaju klasu samoA,
  samo za temu B klasu samoB. Izgled je u public/assets/css/sajt.css.
Gotove strane se čuvaju u repou, pa Cloudflare Pages ne mora ništa da gradi.
"""
import json, re, html, pathlib, sys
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

def logo(klasa, lazy=False, alt="Salaš Ekspres · Food Market"):
    """A: salas_t.svg (plavo-braon), B: salas_w.svg (krem-beli). Pregledač učitava samo jedan."""
    ld = ' loading="lazy"' if lazy else ''
    return (f'<picture><source srcset="/assets/img/salas_w.svg" media="(prefers-color-scheme: dark)">'
            f'<img class="{klasa}" src="/assets/img/salas_t.svg" alt="{e(alt)}" width="1190" height="765"{ld}></picture>')

def ph(k, cls="ph"):
    return f'<div class="{cls}">{ICON["cam"]}{t(k)}</div>'

def redovi(sa_sep):
    out = ""
    for n, s in enumerate(P["svedskiSto"]):
        if sa_sep and n == 3:
            out += '<div class="sep"></div>'
        c = f'{s["cena"]:,}'.replace(",", ".")
        opis = f'<small>{e(s["opis"][0])}</small>' if s.get("opis") else ""
        out += (f'<div class="row" data-stavka="{s["id"]}"><div><b>{e(s["naziv"][0])}</b>{opis}</div>'
                f'<i></i><em>{c}<span>din</span></em></div>')
    return out

def zaglavlje(aktivna):
    dk = "".join(f'<a href="{h}"{" aria-current=page" if s == aktivna else ""}>{t(k)}</a>' for h, k, s in NAV)
    return f'''<header class="top"><div class="wrap">
<a href="/" aria-label="Salaš Ekspres · Food Market">{logo("mini")}</a>
<nav class="dk" aria-label="Glavni meni">{dk}</nav>{LANG}</div>
<nav class="mob" aria-label="Glavni meni">{dk}</nav></header>'''

def podnozje():
    return f'''<footer class="dno"><div class="wrap fgrid">
<div><img class="logo" src="/assets/img/salas_w.svg" alt="Salaš Ekspres · Food Market" width="1190" height="765" loading="lazy">{t("about_s", "p", ' class="samoB"')}
<p class="samoA">Trg Josifa Pančića 2 · Konaci · Kopaonik</p></div>
<div><b class="samoB" style="color:var(--cream2)">{t("nav_contact")}</b>
<p class="samoB" style="margin-top:10px">☎ <a href="{TEL_LINK}">{TEL}</a><br>Trg Josifa Pančića 2<br>Konaci · Sunčani vrhovi</p>
<a class="ig" href="{IG}" target="_blank" rel="noopener">{ICON["ig"]}{IG_IME}</a>
<div class="samoA">☎ <a href="{TEL_LINK}">{TEL}</a></div></div>
<div><small>© 2026 Salaš Ekspres · {t("rights")}</small></div>
</div></footer>
<a class="fab" href="{TEL_LINK}">{ICON["phone"]}{t("btn_call")}</a>
<nav class="bar" aria-label="Brze akcije"><a class="g" href="{TEL_LINK}">{ICON["phone"]}{t("bb_call")}</a><a href="/kontakt/#dostava">{ICON["truck"]}{t("bb_del")}</a><a href="/lokacija/">{ICON["pin"]}{t("bb_map")}</a></nav>'''

def strana(putanja, aktivna, naslov, telo, glava=""):
    klasa = ' class="pocetna"' if aktivna == "pocetna" else ""
    s = f'''<!DOCTYPE html>
<html lang="sr-Latn">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{tx(naslov)}</title>
<meta name="description" content="{tx("meta_desc")}">
<meta name="color-scheme" content="light dark">
<meta name="theme-color" content="#EEF6FE" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#0E2236" media="(prefers-color-scheme: dark)">
<meta property="og:title" content="Salaš Ekspres · Food Market">
<meta property="og:description" content="{tx("meta_desc")}">
<meta property="og:type" content="website">
<link rel="icon" href="/assets/img/salas_t.svg" type="image/svg+xml">
<link rel="preload" href="/assets/fonts/montserrat-latin-800-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/montserrat-latin-ext-800-normal.woff2" as="font" type="font/woff2" crossorigin>
{glava}<link rel="stylesheet" href="/assets/css/sajt.css">
<script>try{{if(!sessionStorage.getItem('intro')&&!matchMedia('(prefers-reduced-motion: reduce)').matches)document.documentElement.classList.add('intro')}}catch(e){{}}</script>
</head>
<body{klasa} data-naslov="{naslov}">
{zaglavlje(aktivna)}
<main>
{telo}
</main>
{podnozje()}
<script src="/assets/js/recnik.js"></script>
<script src="/assets/js/podaci.js"></script>
<script src="/assets/js/sajt.js"></script>
</body>
</html>
'''
    f = PUB / putanja
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(s, encoding="utf-8")
    print("napravljeno:", f.relative_to(KOREN))

# ================================================================ POČETNA
pocetna = f'''
<div class="hero"><canvas id="sn" aria-hidden="true"></canvas><div class="wrap">
<div class="logo">{logo("", alt="Salaš Ekspres — Food Market")}</div>
<div class="kick" data-i="kicker">{tx("kicker")}</div>
{t("hero_t", "h1")}
{t("hero_s", "p")}
<div class="cta"><a class="btn p" href="/meni/">{ICON["menu"]}{t("btn_menu")}</a><a class="btn o samoA" href="{TEL_LINK}">{ICON["phone"]}{TEL}</a><a class="btn o samoB" href="#kako-do-nas">{ICON["pin"]}{t("btn_way")}</a></div>
<ul class="chips samoA"><li class="chip"><span class="dot"></span>{t("chip_open")} <span data-sati>{SATI}</span></li><li class="chip">{ICON["truck"]}{t("chip_deliv")}</li><li class="chip">{ICON["plate"]}{t("chip_pans")}</li></ul>
</div><div class="scroll" aria-hidden="true"></div></div>

<section id="nudimo"><div class="wrap"><div class="st"><div class="kick" data-i="offer_t">{tx("offer_t")}</div>
{t("offer_t", "h2", ' class="samoA"')}{t("offer_s", "h2", ' class="samoB"')}{t("offer_s", "p", ' class="samoA"')}</div>
<div class="cards">
<div class="card"><span class="n">01</span><div class="b">{BEDZ["sv"]}</div>{t("b_sv", "h3")}{t("b_sv_s", "small")}</div>
<div class="card"><span class="n">02</span><div class="b">{BEDZ["gp"]}</div>{t("b_gp", "h3")}{t("b_gp_s", "small")}</div>
<div class="card"><span class="n">03</span><div class="b">{BEDZ["pek"]}</div>{t("b_pek", "h3")}{t("b_pek_s", "small")}</div>
<div class="card fogc"><span class="n">04</span><div class="b">{FOG}</div><h3>FOOT OG Burger</h3><small>Smash burgeri · Pinsa · Načosi</small></div>
</div>
<div class="partners samoA">{t("partners_t", "h4")}
<div class="prow">{FOG}<img src="/assets/img/stamevski.webp" alt="Stamevski" width="260" height="196" loading="lazy"><img src="/assets/img/pinsa.webp" alt="Pinsa Bar Kopaonik" width="260" height="260" loading="lazy"><img src="/assets/img/nacosi.webp" alt="Načosi" width="198" height="260" loading="lazy"></div></div>
</div></section>

<section id="cenovnik" style="padding-top:10px"><div class="wrap split">
<div><div class="st"><div class="kick" data-i="price_k">{tx("price_k")}</div>{t("price_t", "h2")}</div>
<div class="price"><div class="k samoA" data-i="price_k">{tx("price_k")}</div>{redovi(True)}</div>
<div class="more"><a class="btn p" href="/meni/">{t("full_menu")} {ICON["arrow"]}</a></div></div>
{ph("ph1", "photo")}
<div class="deliv samoA"><canvas id="sn2" aria-hidden="true"></canvas><div class="in"><div class="line">{ICON["truck"]}</div>
{t("deliv_t", "h3")}{t("deliv_s", "p")}<a class="btn" href="{TEL_LINK}">{ICON["phone"]}{TEL}</a></div></div>
</div></section>

<section id="kako-do-nas" style="padding-top:10px"><div class="wrap">
<div class="st samoA">{t("loc_t", "h2")}</div>
<div class="map samoA"><a class="img" href="/lokacija/" aria-label="{tx("loc_t")}"><span class="pin">📍 {t("here")}</span></a>
<div class="txt">{t("loc_s", "p")}<div class="btns"><a class="btn p" {NAV_ATR}>{ICON["pin"]}{t("btn_nav")}</a><a class="btn o" href="/mapa-3d/">{ICON["cube"]}{t("btn_3d")}</a></div></div></div>
<div class="d3"><div class="play">{ICON["cube"]}</div><div class="in"><div class="kick" data-i="nav_loc">{tx("nav_loc")}</div>
{t("3d_t", "h3")}{t("3d_s", "p")}
<div class="cta"><a class="btn p" href="/mapa-3d/">{ICON["cube"]}{t("btn_3d")}</a><a class="btn o" {NAV_ATR}>{ICON["pin"]}{t("btn_nav")}</a></div></div></div>
<div class="addr">{ICON["pin"]}{t("loc_s")}</div>
</div></section>

<section id="dostava-b" class="samoB" style="padding-top:0"><div class="wrap"><div class="del"><div>{t("deliv_t", "h3")}{t("deliv_s", "p")}</div>
<a class="btn" href="{TEL_LINK}">{ICON["phone"]}{TEL}</a></div></div></section>

<section id="galerija" class="samoA" style="padding-top:10px"><div class="wrap"><div class="st">{t("gal_t", "h2")}</div>
<div class="gal">{ph("ph1")}{ph("ph2")}{ph("ph3")}{ph("ph4")}{ph("ph5")}</div></div></section>
'''
strana("index.html", "pocetna", "meta_home", pocetna,
       '<link rel="preload" href="/assets/img/hero_noc.jpg" as="image" media="(prefers-color-scheme: dark)">\n')

# ================================================================ MENI
meni = f'''
<section class="strana"><div class="wrap split jedna" style="align-items:start">
<div><div class="st"><div class="kick" data-i="price_k">{tx("price_k")}</div>{t("nav_menu", "h1")}</div>
<div class="price"><div class="k samoA" data-i="price_k">{tx("price_k")}</div>{redovi(True)}</div>
{t("board", "p", ' class="napomena"')}
<div id="ostatak-menija"></div>
{t("menu_more", "p", ' class="napomena"')}</div>
{ph("ph1", "photo")}
</div></section>
'''
strana("meni/index.html", "meni", "meta_menu", meni)

# ================================================================ GALERIJA
galerija = f'''
<section class="strana"><div class="wrap"><div class="st"><div class="kick" data-i="kicker">{tx("kicker")}</div>{t("gal_t", "h1")}</div>
<div class="gal">{ph("ph1")}{ph("ph2")}{ph("ph3")}{ph("ph4")}{ph("ph5")}{ph("ph6")}{ph("ph7")}</div></div></section>
'''
strana("galerija/index.html", "galerija", "meta_gal", galerija)

# ================================================================ LOKACIJA
lokacija = f'''
<section class="strana"><div class="wrap">
<div class="st"><div class="kick" data-i="nav_loc">{tx("nav_loc")}</div>{t("loc_t", "h1")}{t("loc_s", "p")}</div>
<div class="cta" style="margin-top:0"><a class="btn p" {NAV_ATR}>{ICON["pin"]}{t("btn_nav")}</a><a class="btn o" href="{TEL_LINK}">{ICON["phone"]}{TEL}</a></div>

<div class="blok">{t("gmaps", "h2")}
<div class="okvir"><iframe src="{GMAPS_EMBED}" title="Google Maps" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe></div></div>

<div class="blok">{t("here", "h2")}
<div class="slika-mape"><img src="/assets/img/mapa_flajer.jpg" alt="Mapa: Salaš Ekspres, Konaci, Kopaonik" width="1000" height="1208" loading="lazy"></div></div>

<div class="blok" id="mapa-3d">{t("3d_t", "h2")}
<div class="okvir"><div class="pokreni"><button type="button" class="btn p" data-ucitaj-3d>{ICON["cube"]}{t("btn_3d")}</button>{t("3d_lazy", "p")}</div></div>
<div class="cta" style="justify-content:flex-start"><a class="btn o" href="/mapa-3d/">{t("3d_full")} {ICON["arrow"]}</a></div></div>
</div></section>
'''
strana("lokacija/index.html", "lokacija", "meta_loc", lokacija)

# ================================================================ KONTAKT / DOSTAVA
kontakt = f'''
<section class="strana"><div class="wrap">
<div class="st"><div class="kick" data-i="kicker">{tx("kicker")}</div>{t("contact_t", "h1")}</div>
<div class="kgrid">
<div class="kartica">{t("phone", "h2")}<a class="velik" href="{TEL_LINK}">{TEL}</a>
<div class="cta" style="justify-content:flex-start;margin-bottom:0"><a class="btn p" href="{TEL_LINK}">{ICON["phone"]}{t("btn_call")}</a></div></div>
<div class="kartica">{t("hours", "h2")}<p class="velik" data-sati>{SATI}</p></div>
<div class="kartica">{t("address", "h2")}<p>{e(P["adresa"])}<br>{e(P["mesto"])}</p>
<div class="cta" style="justify-content:flex-start;margin-bottom:0"><a class="btn o" href="/lokacija/">{ICON["pin"]}{t("bb_map")}</a></div></div>
</div>
<div class="blok kartica" id="dostava">{t("deliv_t", "h2")}{t("deliv_s", "p")}
<ol class="koraci"><li>{t("st1")}</li><li>{t("st2")}</li><li>{t("st3")}</li></ol>
<a class="btn p" href="{TEL_LINK}">{ICON["phone"]}{TEL}</a></div>
<div class="blok kartica">{t("follow", "h2")}<a class="btn o" href="{IG}" target="_blank" rel="noopener">{ICON["ig"]}{IG_IME}</a></div>
</div></section>
'''
strana("kontakt/index.html", "kontakt", "meta_contact", kontakt)

# ================================================================ 404
strana("404.html", "", "meta_404", f'''
<section class="e404"><div class="wrap"><div class="st">{t("e404_t", "h1")}</div>
<div class="cta"><a class="btn p" href="/">{t("e404_b")}</a></div></div></section>
''')
