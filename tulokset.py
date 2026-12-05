#tallentaa tulokset, tulokset.txt tiedostoon

def tallenna_tulos(nimi, reitti, paastot):
    with open("tulokset.txt", "a", encoding="utf-8") as tiedosto:
        tiedosto.write(nimi + ";" + reitti + ";" + str(paastot) + "\n")

#lukee ja tulostaa tulokset
def nayta_tulokset():
    try:
        with open("tulokset.txt", "r", encoding="utf-8") as tiedosto:
            print("Aiemmat tulokset:")
            for rivi in tiedosto:
                osat = rivi.strip().split(";")
                print(osat[0], "-", osat[1], "- päästöt:", osat[2])
    except FileNotFoundError:
        print("Ei vielä tuloksia.")