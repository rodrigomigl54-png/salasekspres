/* Podaci o lokalu, cene i meni na jednom mestu.
   Cene su KONAČNE, u dinarima. Nazivi stavki su [srpski, engleski, rumunski]. */
window.PODACI={
"telefon":"065 345 0355",
"telefonLink":"tel:+381653450355",
"instagram":"https://www.instagram.com/salasekspresfoodmarket",
"instagramIme":"@salasekspresfoodmarket",
"adresa":"Trg Josifa Pančića br. 2",
"mesto":"Konaci, Sunčani vrhovi, Kopaonik",
"radnoVreme":{"od":"08","do":"22","primer":true},
"mapa":{
  "upit":"Konaci, Sunčani vrhovi, Kopaonik",
  "googleLink":"",
  "napomena":"Pin je procena dok ne stigne tačan Google Maps link."
},
"svedskiSto":[
  {"id":"dorucak","cena":850,"naziv":["Doručak","Breakfast","Mic dejun"]},
  {"id":"rucak","cena":1800,"naziv":["Ručak","Lunch","Prânz"]},
  {"id":"vecera","cena":1800,"naziv":["Večera","Dinner","Cină"]},
  {"id":"pansion","cena":4095,"naziv":["Pansion","Full board","Pensiune completă"],
   "opis":["doručak, ručak, večera","breakfast, lunch, dinner","mic dejun, prânz, cină"]},
  {"id":"polupansion","cena":2808,"naziv":["Polupansion","Half board","Demipensiune"],
   "opis":["doručak, večera","breakfast, dinner","mic dejun, cină"]}
],
/* Ostatak menija: dodaje se kad stigne ceo meni sa cenama. Primer:
   {"kategorija":["Pekara","Bakery","Brutărie"],
    "stavke":[{"naziv":["...","...","..."],"cena":0}]} */
"meni":[]
};
