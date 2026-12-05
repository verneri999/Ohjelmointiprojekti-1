# Lentopeli

Komentorivillä pelattava tekstiseikkailupeli pythonilla.

## Idea ja tavoite

Pelaaja on lentäjä, joka valitsee maanosan ja lentää sen maiden välillä.
Tavoitteena on päästä perille ilman, että polttoaine loppuu, tekemällä
matkan varrella päätöksiä. Jos polttoaine loppuu, häviät pelin.

## Pelin kulku

Ensin kysytään pelaajan nimi ja ikä. Sitten avautuu
päävalikko, josta voi valita uuden pelin, ohjeet, tulokset tai lopettaa.

Uudessa pelissä valitaan ensin kone (Pienkone, Matkustajakone tai Hävittäjä)
ja sitten reitti (Eurooppa, Aasia tai Afrikka). Pelaaja lentää maasta
toiseen, ja matkan varrella hän tekee valintoja, jotka vaikuttavat
polttoaineeseen ja päästöihin. Jos pelaaja pääsee perille, hänen nimensä,
reittinsä ja päästönsä tallennetaan tiedostoon tulokset.txt.

## Kestävä kehitys

Jokainen lento lisää päästöjä. Pelissä voi tehdä ympäristöystävällisiä
valintoja, kuten tankata biopolttoainetta, jotka pienentävät päästöjä.

## Tiedostot

main.py: pääohjelma ja valikot
lentokone.py: Lentokone-luokka
reitit.py: kolme reittiä
tulokset.py: tulosten tallennus ja lukeminen