
#Exercitiu 1

# note = {
#     1: "Insuficient",
#     2: "Suficient",
#     3: "Bine",
#     4: "Foarte bine",
#     5: "Excelent"
# }

# nota = int(input("Grade? "))

# if nota in note:
#     print(note[nota])
# else:
#     print("Nota introdusa nu este valida!")


#Exercitiu 2

# limbi = {
#     "ro": "Salut",
#     "en": "Hello",
#     "de": "Hallo",
#     "fr": "Bonjour",
#     "es": "Hola",
#     "it": "Ciao"
# }

# limba = input("Enter language? ").lower().strip()

# if limba in limbi:
#     print(limbi[limba])
# else:
#     print("Limba introdusa nu este disponibila!")

#Exercitiu 3

# limbi = {
#     "ro": "Salut",
#     "en": "Hello",
#     "de": "Hallo",
#     "fr": "Bonjour",
#     "es": "Hola",
#     "it": "Ciao"
# }

# def salut(nume, limba):
#     if limba in limbi:
#         print(limbi[limba], nume)
#     else:
#         print("Limba introdusa nu este disponibila!")

# nume = input("Introduceti numele: ").strip()
# limba = input("Introduceti codul limbii: ").lower().strip()

# salut(nume, limba)


#Exercitiu 4    

def este_palindrom(s):
    if s == s[::-1]:
        return True
    else:
        return False

cuvant = input("Introduceti un cuvant: ").lower().strip()

if este_palindrom(cuvant):
    print("Cuvantul este palindrom!")
else:
    print("Cuvantul nu este palindrom!")

