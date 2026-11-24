import random


class Lotto:
    def genereaza_numere(self):
        return random.sample(range(1, 50), 6)


class Ticket:
    def __init__(self):
        self.numere = []

    def citeste_numere(self):
        print("Introdu 6 numere diferite intre 1 si 49:")

        while len(self.numere) < 6:
            try:
                numar = int(input("Introdu un numar: "))

                if numar < 1 or numar > 49:
                    print("Numarul trebuie sa fie intre 1 si 49!")

                elif numar in self.numere:
                    print("Ai introdus deja acest numar!")

                else:
                    self.numere.append(numar)

            except ValueError:
                print("Introdu un numar valid!")

    def verifica_bilet(self, numere_extrase):
        return sorted(self.numere) == sorted(numere_extrase)


# Generam numerele castigatoare
joc = Lotto()
numere_extrase = joc.genereaza_numere()

# Citim numerele utilizatorului
bilet = Ticket()
bilet.citeste_numere()

# Afisam rezultatul
print("Numerele tale:", bilet.numere)
print("Numerele extrase:", numere_extrase)

if bilet.verifica_bilet(numere_extrase):
    print("Felicitari! Ai castigat!")
else:
    print("Din pacate, nu ai castigat!")