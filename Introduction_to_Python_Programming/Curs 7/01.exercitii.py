
##Exercitiu 1:
# def verifica_acces(varsta, sex):

#     if varsta > 70:
#         return "Acces interzis!"
#     elif sex not in ["M", "F"] and varsta < 16:
#         return "Acces interzis!"
#     elif sex == "M" and varsta < 18:
#         return "Acces interzis!"
#     elif sex == "F" and varsta < 16:
#         return "Acces interzis!"
#     else:
#         return "Acces permis!"

# varsta = int(input("Introduceti varsta: "))
# sex = input("Introduceti sexul (M/F): ").upper()

# print(verifica_acces(varsta, sex))


##Exercitiu 2:
# def verifica_acces(varsta, sex):
#     if varsta < 0 or sex not in ["M", "F"]:
#         return "Date introduse incorect!"
#     elif (sex == "M" and 18 <= varsta <= 70) or (sex == "F" and 16 <= varsta <= 70):
#         return "Acces permis!"
#     else:
#         return "Acces interzis!"

# varsta = int(input("Introduceti varsta: "))
# sex = input("Introduceti sexul (M/F): ").upper()

# print(verifica_acces(varsta, sex))

##Ecercitiu 3:
# def verifica_acces(varsta, sex):

#     if varsta < 0 or sex not in ["M", "F"]:
#         return "Date introduse incorect!"
#     elif sex == "M" and varsta in range(18, 71):
#         return "Acces permis!"
#     elif sex == "F" and varsta in range(16, 71):
#         return "Acces permis!"
#     else:
#         return "Acces interzis!"

# varsta = int(input("Introduceti varsta: "))
# sex = input("Introduceti sexul (M/F): ").upper()

# print(verifica_acces(varsta, sex))

##Exercitiu 4:

luni = ["ianuarie", "februarie", "martie", "aprilie",
        "mai", "iunie", "iulie", "august",
        "septembrie", "octombrie", "noiembrie", "decembrie"]
luna = input("Introduceti luna: ").lower()

numar_luna = 0
for i in range(12):
    if luna == luni[i]:
        numar_luna = i + 1
        break
if numar_luna in [1, 3, 5, 7, 8, 10, 12]:
    print("Luna", luna, "are 31 de zile.")
elif numar_luna in [4, 6, 9, 11]:
    print("Luna", luna, "are 30 de zile.")
elif numar_luna == 2:

    an = int(input("Introduceti anul: "))

    if (an % 4 == 0 and an % 100 != 0) or an % 400 == 0:
        print("Luna februarie are 29 de zile.")
    else:
        print("Luna februarie are 28 de zile.")
else:
    print("Luna introdusa nu este valida!")
