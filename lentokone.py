#luodaan lentokone jolla on polttoaine, kulutus ja päästöt

class Lentokone:
    def __init__(self, nimi, polttoaine, kulutus):
        self.nimi = nimi
        self.polttoaine = polttoaine
        self.kulutus = kulutus
        self.paastot = 0


    def lenna(self):
        self.polttoaine -= self.kulutus
        self.paastot += self.kulutus


    def tankkaa(self, maara):
        self.polttoaine += maara

#luo 3 eri lentokonetta mistä voi valita
def luo_koneet():
    koneet = []
    koneet.append(Lentokone("Pienkone", 6, 1))
    koneet.append(Lentokone("Matkustajakone", 10, 2))
    koneet.append(Lentokone("Hävittäjä", 9, 3))
    return koneet