import random


class Lotto:
    def genereaza_numere(self):
        return random.sample(range(1, 50), 6)


joc = Lotto()
numere = joc.genereaza_numere()

print("Numerele extrase sunt:", numere)