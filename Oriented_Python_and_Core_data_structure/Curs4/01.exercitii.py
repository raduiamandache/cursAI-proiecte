
#Exercitiu 1:
# class Employee:
#     def __init__(self, name, salary):
#         self.name = name
#         self.salary = salary

#     def display(self):
#         print("Nume angajat:", self.name)
#         print("Salariu lunar:", self.salary, "lei")

#     def increase_salary(self, procent):
#         self.salary = self.salary + self.salary * procent / 100
#         print("Salariul nou este:", self.salary, "lei")

#     def compare_salary(self, other):
#         if self.salary > other.salary:
#             print(self.name, "are salariul mai mare decat", other.name)
#         elif self.salary < other.salary:
#             print(other.name, "are salariul mai mare decat", self.name)
#         else:
#             print("Angajatii au salarii egale")

#     def anual_salary(self):
#         return self.salary * 12


# angajat1 = Employee("Radu", 10000)
# angajat2 = Employee("Alex", 8000)

# angajat1.display()
# angajat2.display()

# angajat1.increase_salary(10)

# angajat1.compare_salary(angajat2)

# print("Salariul anual:", angajat1.anual_salary(), "lei")

#Exercitiu 2:

# class Point:
#     def __init__(self, x, y):
#         self.x = x
#         self.y = y

#     def show(self):
#         print("Coordonatele punctului sunt:", self.x, self.y)

#     def move(self, x, y):
#         self.x = x
#         self.y = y

#     def setToOrigin(self):
#         self.x = 0
#         self.y = 0

#     def dist(self, other):
#         return ((self.x - other.x) ** 2 + (self.y - other.y) ** 2) ** 0.5

# punct1 = Point(3, 4)
# punct2 = Point(6, 8)

# punct1.show()
# punct2.show()

# print("Distanta dintre puncte:", punct1.dist(punct2))

# punct1.move(5, 10)
# punct1.show()

# punct1.setToOrigin()
# punct1.show()

#Exercitiu 3:

class STBCard:
    def __init__(self, nume="Nenominal", calatorii=0, credit=0):
        self.nume = nume
        self.calatorii = calatorii
        self.credit = credit

    def validare_credit(self):
        if self.credit >= 3:
            self.credit = self.credit - 3
            print("Calatorie validata cu credit!")
            print("Credit ramas:", self.credit, "lei")
        else:
            print("Credit insuficient!")

    def validare_calatorie(self):
        if self.calatorii > 0:
            self.calatorii = self.calatorii - 1
            print("Calatorie validata!")
            print("Calatorii ramase:", self.calatorii)
        else:
            print("Nu mai aveti calatorii disponibile!")

    def reincarcare_credit(self, suma):
        if suma > 0:
            self.credit = self.credit + suma
            print("Credit reincarcat cu:", suma, "lei")
        else:
            print("Suma introdusa nu este valida!")

    def reincarcare_calatorii(self, numar):
        if numar > 0:
            self.calatorii = self.calatorii + numar
            print("Calatorii reincarcate:", numar)
        else:
            print("Numarul de calatorii nu este valid!")

    def afisare(self):
        print("Nume:", self.nume)
        print("Calatorii disponibile:", self.calatorii)
        print("Credit disponibil:", self.credit, "lei")


card1 = STBCard("Radu", 5, 20)
card2 = STBCard()

card1.afisare()

card1.validare_credit()
card1.validare_calatorie()

card1.reincarcare_credit(10)
card1.reincarcare_calatorii(3)

card1.afisare()

card2.afisare()
