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
        numere_ghicite = 0

        for numar in self.numere:
            if numar in numere_extrase:
                numere_ghicite += 1

        return numere_ghicite

    def afiseaza_categoria(self, numere_ghicite):
        if numere_ghicite == 6:
            print("Categoria 1 - Ai ghicit 6 numere!")
        elif numere_ghicite == 5:
            print("Categoria 2 - Ai ghicit 5 numere!")
        elif numere_ghicite == 4:
            print("Categoria 3 - Ai ghicit 4 numere!")
        elif numere_ghicite == 3:
            print("Categoria 4 - Ai ghicit 3 numere!")
        else:
            print("Nu ai castigat de data aceasta!")


# Generam numerele castigatoare
joc = Lotto()
numere_extrase = joc.genereaza_numere()

# Citim numerele utilizatorului
bilet = Ticket()
bilet.citeste_numere()

# Verificam cate numere au fost ghicite
numere_ghicite = bilet.verifica_bilet(numere_extrase)

# Afisam rezultatele
print("\nNumerele tale:", sorted(bilet.numere))
print("Numerele extrase:", sorted(numere_extrase))
print("Ai ghicit", numere_ghicite, "numere!")

# Afisam categoria
bilet.afiseaza_categoria(numere_ghicite)