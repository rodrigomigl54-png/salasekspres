# Salaš Ekspres · Food Market: sajt

Statički sajt (HTML/CSS/JS), bez build koraka. Sve što se objavljuje je u folderu `public/`.

## Teme
Jedan kod, dve teme, bira se automatski po režimu telefona (`prefers-color-scheme`):
- **A „Zimska bajka“**: svetli režim
- **B „Planinska noć“**: tamni režim

Boje obe teme su CSS promenljive na vrhu fajla `public/assets/css/sajt.css`.

## Uvodni let
Skrol na početnoj pomera 96 kadrova drona (`public/assets/let/m` uspravno, `/d` položeno) do lokala, pa ulazi unutra.
Ko ima isključene animacije vidi mirnu naslovnu sliku.
Kratak edit za galeriju je `public/assets/video/edit.mp4`, ceo snimak drona je `dron.mp4` (oba bez zvuka).

## Radno vreme
Na sajtu se prikazuje tek kad se u `podaci.js` upiše tačno vreme i `"potvrdjeno":true`.

## Gde se šta menja
| Šta | Fajl |
|---|---|
| Tekstovi SR / EN / RO | `public/assets/js/recnik.js` |
| Cene, telefon, radno vreme, adresa, meni | `public/assets/js/podaci.js` |
| Izgled (obe teme), intro | `public/assets/css/sajt.css` |
| Jezik, uvodni let, žičara, računanje pansiona, sneg, intro | `public/assets/js/sajt.js` |
| Raspored strana, zaglavlje, podnožje | `alati/strane.py` |
| Fotografije | `public/assets/foto/` (po dve veličine: 800 i 1600) |
| Bedževi sa flajera | `alati/bedzevi.py` |
| 3D mapa (kopija repoa salas-3D) | `public/mapa-3d/` |

Posle izmene u `recnik.js`, `podaci.js` ili `alati/` pokreni:
```
python3 alati/strane.py
```
Skripta ponovo pravi HTML strane (`index.html`, `meni/`, `galerija/`, `lokacija/`, `kontakt/`, `404.html`).

## Lokalni pregled
```
cd public && python3 -m http.server 8000
```
pa otvori http://localhost:8000.

## Objavljivanje: Cloudflare Pages
- Framework preset: **None**
- Build command: *(prazno)*
- Build output directory: **public**
Svaki push na glavnu granu se sam objavljuje.
