#Exercitiu 1: 

# def filtreaza_cuvinte(lista):
#     lista_noua = []

#     for cuvant in lista:
#         if len(cuvant) > 5:
#             lista_noua.append(cuvant)

#     return lista_noua


# cuvinte = ["mere", "banana", "portocala", "kiwi", "ananas", "pepene"]

# rezultat = filtreaza_cuvinte(cuvinte)

# print(rezultat)

#Exercitiu 2:

# def al_doilea_minim(lista):
#     lista = sorted(set(lista))
#     return lista[1]

# numere = [10, 2, 30, 50, 300, 10]

# rezultat = al_doilea_minim(numere)

# print("Al doilea cel mai mic numar este:", rezultat)

#Exercitiu 3:

class Account:
    def __init__(self, balanta):
        self.balanta = balanta

    def withdraw(self, scoate_bani):
        if scoate_bani <= 0:
            print("Suma trebuie sa fie mai mare decat 0!")
        elif scoate_bani > self.balanta:
            print("Fonduri insuficiente!")
        else:
            self.balanta -= scoate_bani
            print("Ati retras:", scoate_bani, "lei")

    def add_money(self, adauga_bani):
        if adauga_bani <= 0:
            print("Suma trebuie sa fie mai mare decat 0!")
        else:
            self.balanta += adauga_bani
            print("Ati adaugat:", adauga_bani, "lei")

    def show_balance(self):
        print("Balanta curenta este:", self.balanta, "lei")


cont1 = Account(1000)

cont1.show_balance()
cont1.add_money(500)
cont1.withdraw(300)
cont1.show_balance()
