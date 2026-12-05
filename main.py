from lentokone import Lentokone, luo_koneet
from reitit import eurooppa, aasia, afrikka
from tulokset import tallenna_tulos, nayta_tulokset

#pelaajan nimi ja ikä
class Pelaaja:
    def __init__(self, nimi, ika):
        self.nimi = nimi
        self.ika = ika

#kysyy iän
def kysy_ika():
    while True:
        try:
            ika = int(input("Ikä: "))
        except ValueError:
            print("Anna ikä numerona.")
            continue

        if ika < 12:
            print("")
            exit()
        return ika


#ohjeet
def ohjeet():
    print("Tavoite on lentää eurooppa, afrikka tai aasian maita läpi")
    print("Häviät jos polttoaine loppuu")

#lentokoneen valinta
def valitse_kone():
    koneet = luo_koneet()

    while True:
        print()
        print("Valitse lentokone:")
        print("1. Pienkone")
        print("2. Matkustajakone")
        print("3. Hävittäjä")
        valinta = input("Valitse: ")

        if valinta == "1":
            return koneet[0]
        elif valinta == "2":
            return koneet[1]
        elif valinta == "3":
            return koneet[2]
        else:
            print("Valitse 1-3")


#reiti valinta
def reitti():
    while True:
        print()
        print("Valitse reitti:")
        print("1. Eurooppa")
        print("2. Aasia")
        print("3. Afrikka")
        valinta = input("Valitse reitti: ")

        if valinta == "1":
            print("Valitsit Euroopan")
            return "1"
        elif valinta == "2":
            print("Valitsit Aasian")
            return "2"
        elif valinta == "3":
            print("Valitsit Afrikan")
            return "3"
        else:
            print("Valitse 1-3")


def aloita_peli(pelaaja):
    kone = valitse_kone()
    print("Valitsit:", kone.nimi)

    valittu_reitti = reitti()

    if valittu_reitti == "1":
        eurooppa(kone)
    elif valittu_reitti == "2":
        aasia(kone)
    elif valittu_reitti == "3":
        afrikka(kone)
    if kone.polttoaine >= 0:
        if valittu_reitti == "1":
            reitin_nimi = "Eurooppa"
        elif valittu_reitti == "2":
            reitin_nimi = "Aasia"
        else:
            reitin_nimi = "Afrikka"
        tallenna_tulos(pelaaja.nimi, reitin_nimi, kone.paastot)
    

#päävalikko
def paavalikko(pelaaja):
    while True:
        print()
        print("1. Uusi peli")
        print("2. Ohjeet")
        print("3. Aiemmat tulokset")
        print("4. Lopeta")
        valinta = input("Valitse: ")

        if valinta == "1":
            aloita_peli(pelaaja)
        elif valinta == "2":
            print()
            ohjeet()
        elif valinta == "3":
            print()
            nayta_tulokset()
        elif valinta == "4":
            print("Kiitos pelaamisesta")
            break
        else:
            print("Valitse 1-4")

#
#pääohjelma
#

nimi = input("Nimi: ")
ika = kysy_ika()

pelaaja = Pelaaja(nimi, ika)
print("Tervetuloa!", pelaaja.nimi)
paavalikko(pelaaja)