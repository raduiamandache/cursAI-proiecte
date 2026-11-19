
#Exercitiu 1: 

# def procesator_text(text):
#     vocale = "aeiouAEIOU"
#     nr_vocale = 0
#     nr_consoane = 0

#     for litera in text:
#         if litera.isalpha():
#             if litera in vocale:
#                 nr_vocale += 1
#             else:
#                 nr_consoane += 1

#     rezultat = {
#         "vocale": nr_vocale,
#         "consoane": nr_consoane
#     }

#     return rezultat


# input_string = "Salutare, ce mai faci?!"

# print(procesator_text(input_string))

#Exercitiu 2:


# class ProcesatorText:

#     def __init__(self, text):
#         self.text = text
#         self.vocale = "aeiouAEIOU"

#     def fara_consoane(self):
#         rezultat = ""

#         for litera in self.text:
#             if litera in self.vocale or not litera.isalpha():
#                 rezultat += litera

#         return rezultat

#     def fara_vocale(self):
#         rezultat = ""

#         for litera in self.text:
#             if litera not in self.vocale:
#                 rezultat += litera

#         return rezultat

#     def inversare_text(self):
#         return self.text[::-1]

# text = ProcesatorText("Salutare, ce mai faci?!")

# print("Fara consoane:", text.fara_consoane())
# print("Fara vocale:", text.fara_vocale())
# print("Text inversat:", text.inversare_text())


#Exercitiu 3:


# def calcul_bancnote(suma):
  

#     zeci = suma // 10
#     suma = suma % 10

#     cinci = suma // 5
#     suma = suma % 5

#     doi = suma // 2
#     suma = suma % 2

#     unu = suma

#     print("Tens:", zeci)
#     print("Fives:", cinci)
#     print("Two's:", doi)
#     print("Ones:", unu)

# suma = int(input("Introduceti suma: "))
# calcul_bancnote(suma)

#Exercitiu 4:


class Bancnote:

    def __init__(self, moneda, suma):
        self.moneda = moneda.upper()
        self.suma = suma

    def calcul_bancnote(self):

        bancnote = {
            "RON": [500, 200, 100, 50, 20, 10, 5, 2, 1],
            "EURO": [500, 200, 100, 50, 20, 10, 5],
            "DOLLAR": [100, 50, 20, 10, 5, 2, 1],
            "FORINT": [20000, 10000, 5000, 2000, 1000, 500],
            "YEN": [10000, 5000, 2000, 1000]
        }

        if self.moneda not in bancnote:
            print("Moneda invalida!")
            return

        suma_ramasa = self.suma
        i = 0

        while i < len(bancnote[self.moneda]):
            valoare = bancnote[self.moneda][i]

            numar = suma_ramasa // valoare
            suma_ramasa = suma_ramasa % valoare

            print(valoare, ":", numar)

            i += 1

        if suma_ramasa > 0:
            print("Suma ramasa:", suma_ramasa)


moneda = input("Introduceti moneda: ")
suma = int(input("Introduceti suma: "))

if suma >= 0:
    obiect = Bancnote(moneda, suma)
    obiect.calcul_bancnote()
else:
    print("Suma trebuie sa fie pozitiva!")

#Exercitiu 5:

