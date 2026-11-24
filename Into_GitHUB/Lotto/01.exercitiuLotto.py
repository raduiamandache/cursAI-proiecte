import random


class Lotto:
    def genereaza_numar(self):
        return random.randint(1, 49)


joc = Lotto()
print(joc.genereaza_numar())