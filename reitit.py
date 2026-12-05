import random


#Euroopan reitti


def eurooppa(kone):
    print()
    print("Lähdet Helsingistä Berliiniin")
    kone.lenna()
    print("Bensaa jäljellä:", kone.polttoaine)

    print()
    print("Olet Berliinissä. Tankataanko?")
    print("1. Joo")
    print("2. Ei")
    valinta = input("Valitse: ")
    if valinta == "1":
        kone.tankkaa(3)
    print("Bensaa jäljellä:", kone.polttoaine)

    print()
    print("Pariisin suunnalla on myrsky")
    print("1. Mennään suoraan läpi")
    print("2. Kierretään (kuluu enemmän bensaa)")
    valinta = input("Valitse: ")
    if valinta == "2":
        kone.lenna()
    kone.lenna()
    print("Bensaa jäljellä:", kone.polttoaine)

    print()
    print("Viimeinen lento Pariisista Lontooseen")
    kone.lenna()

    print()
    if kone.polttoaine < 0:
        print("Bensa loppui, hävisit")
    else:
        print("Pääsit Lontooseen, voitit!")
        print("Päästöt:", kone.paastot)


#Aasian reitti


def aasia(kone):
    print()
    print("Lähdet Helsingistä Dubaihin")
    kone.lenna()
    print("Bensaa jäljellä:", kone.polttoaine)

    print()
    print("Dubaissa voi tankata")
    print("1. Normi bensa (+3 bensaa, +2 päästöjä)")
    print("2. Biopolttoaine (+2 bensaa, ei päästöjä)")
    print("3. Ei tankata")
    valinta = input("Valitse: ")
    if valinta == "1":
        kone.tankkaa(3)
        kone.paastot += 2
    elif valinta == "2":
        kone.tankkaa(2)
    print("Bensaa jäljellä:", kone.polttoaine)

    print()
    print("Delhin lähellä on hiekkamyrsky")
    print("1. Lennetään yli (kuluu enemmän bensaa)")
    print("2. Lennetään läpi (voi mennä huonosti)")
    valinta = input("Valitse: ")
    if valinta == "1":
        kone.lenna()
    else:
        if random.randint(1, 2) == 1:
            print("Hiekkaa meni moottoriin, -2 bensaa")
            kone.polttoaine -= 2
        else:
            print("Selvisit myrskystä")
    kone.lenna()
    print("Bensaa jäljellä:", kone.polttoaine)

    print()
    print("Tokioon on pitkä matka")
    print("1. Lennetään suoraan")
    print("2. Käydään Pekingissä tankkaamassa (+2)")
    valinta = input("Valitse: ")
    if valinta == "2":
        kone.tankkaa(2)
    kone.lenna()

    print()
    if kone.polttoaine < 0:
        print("Bensa loppui, hävisit")
    else:
        print("Pääsit Tokioon, voitit!")
        print("Päästöt:", kone.paastot)


#
# Afrikan reitti


def afrikka(kone):
    print()
    print("Lähdet Helsingistä Kairoon")
    kone.lenna()
    print("Bensaa jäljellä:", kone.polttoaine)

    print()
    print("Kairossa on tosi kuuma ja moottori lämpenee")
    print("1. Odotetaan iltaan")
    print("2. Lähdetään heti (kuluu enemmän bensaa)")
    valinta = input("Valitse: ")
    if valinta == "2":
        kone.polttoaine -= 1
    kone.lenna()
    print("Bensaa jäljellä:", kone.polttoaine)

    print()
    print("Moottorista alkaa kuulua outoa ääntä")
    print("1. Laskeudutaan korjaamaan (kuluu bensaa)")
    print("2. Jatketaan ja toivotaan parasta")
    valinta = input("Valitse: ")
    if valinta == "1":
        kone.lenna()
        print("Mekaanikko korjasi moottorin")
    else:
        if random.randint(1, 2) == 1:
            print("Moottori hajosi melkein, -3 bensaa")
            kone.polttoaine -= 3
        else:
            print("Ääni loppui itsestään")

    print()
    print("Viimeinen tankkauspaikka ennen Kapkaupunkia")
    print("1. Tankataan (+3)")
    print("2. Ei tankata")
    valinta = input("Valitse: ")
    if valinta == "1":
        kone.tankkaa(3)
    kone.lenna()

    print()
    if kone.polttoaine < 0:
        print("Bensa loppui, hävisit")
    else:
        print("Pääsit Kapkaupunkiin, voitit!")
        print("Päästöt:", kone.paastot)