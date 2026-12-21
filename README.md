# Salaš Ekspres · Food Market: sajt

Statički sajt (HTML/CSS/JS), bez build koraka. Sve što se objavljuje je u folderu `public/`.

## Teme
Jedan kod, dve teme, bira se automatski po režimu telefona (`prefers-color-scheme`):
- **A „Zimska bajka“**: svetli režim
- **B „Planinska noć“**: tamni režim

Boje i raspored: `public/assets/css/sajt.css` (prvi deo je tema A, blok `@media (prefers-color-scheme:dark)` je tema B).
Delovi strane samo za jednu temu imaju klasu `samoA` ili `samoB`.

## Gde se šta menja
| Šta | Fajl |
|---|---|
| Tekstovi SR / EN / RO | `public/assets/js/recnik.js` |
| Cene, telefon, radno vreme, adresa, meni | `public/assets/js/podaci.js` |
| Izgled (obe teme), intro | `public/assets/css/sajt.css` |
| Jezik, sneg, intro, 3D mapa na klik | `public/assets/js/sajt.js` |
| Raspored strana, zaglavlje, podnožje | `alati/strane.py` |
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
