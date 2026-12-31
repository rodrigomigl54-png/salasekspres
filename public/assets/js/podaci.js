/* Podaci o lokalu, cene i ponuda na jednom mestu.
   Cene su KONAČNE (iste kao na štampanim tablama). Nazivi su [srpski, engleski, rumunski].
   cena: broj, raspon [od, do] ili null (bez cene) · val: "din" ili "€" */
window.PODACI={
"telefon":"065 345 0355",
"telefonLink":"tel:+381653450355",
"instagram":"https://www.instagram.com/salasekspresfoodmarket",
"instagramIme":"@salasekspresfoodmarket",
"adresa":"Trg Josifa Pančića br. 2",
"mesto":"Konaci, Sunčani vrhovi, Kopaonik",
/* Radno vreme se prikazuje na sajtu tek kad "potvrdjeno" bude true. */
"radnoVreme":{"od":"08","do":"22","potvrdjeno":false},
"mapa":{
  "upit":"Konaci, Sunčani vrhovi, Kopaonik",
  "googleLink":"",
  "napomena":"Pin je procena dok ne stigne tačan Google Maps link."
},
"svedskiSto":[
  {"id":"dorucak","cena":850,"val":"din","naziv":["Doručak","Breakfast","Mic dejun"],"foto":"dorucak"},
  {"id":"rucak","cena":1800,"val":"din","naziv":["Ručak","Lunch","Prânz"],"foto":"rucak"},
  {"id":"vecera","cena":1800,"val":"din","naziv":["Večera","Dinner","Cină"],"foto":"vecera"}
],
"pansion":[
  {"id":"pansion","cena":35,"val":"€","naziv":["Pansion","Full board","Pensiune completă"],
   "opis":["doručak, ručak, večera","breakfast, lunch, dinner","mic dejun, prânz, cină"]},
  {"id":"polupansion","cena":24,"val":"€","naziv":["Polupansion","Half board","Demipensiune"],
   "opis":["doručak, večera","breakfast, dinner","mic dejun, cină"]}
],
"pansionNajmanjeDana":3,
"ponuda":[
  {"id":"pinsa","cena":[1190,1490],"val":"din","slika":"pinsa","naziv":["Pinsa","Pinsa","Pinsa"],"opis":["Pinsa Bar Kopaonik","Pinsa Bar Kopaonik","Pinsa Bar Kopaonik"]},
  {"id":"pile","cena":3500,"val":"din","slika":"gp","naziv":["Grill pile celo","Whole grilled chicken","Pui întreg la grătar"],"opis":["Pravo sa roštilja","Straight from the grill","Direct de pe grătar"]},
  {"id":"burger","cena":null,"val":"","slika":"fog","naziv":["Foot OG Burger","Foot OG Burger","Foot OG Burger"],"opis":["Smash burgeri","Smash burgers","Smash burgeri"]},
  {"id":"pekara","cena":null,"val":"","slika":"pek","naziv":["Pekara","Bakery","Brutărie"],"opis":["Sveže svakog jutra","Fresh every morning","Proaspăt în fiecare dimineață"]},
  {"id":"kolaci","cena":null,"val":"","slika":"stamevski","naziv":["Kolači Stamevski","Stamevski cakes","Prăjituri Stamevski"],"opis":["Moj slatkiš od 1953.","My sweet since 1953","Dulcele meu din 1953"]},
  {"id":"meksicko","cena":null,"val":"","slika":"nacosi","naziv":["Načosi","Nachos","Nachos"],"opis":["Meksički specijaliteti","Mexican specialities","Specialități mexicane"]}
]
};
