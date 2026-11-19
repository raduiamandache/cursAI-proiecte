

##Definim functia pentru numararea vocalelor din numele clientului
def numar_vocale(nume):

##Definim lista cu vocalele mici si mari
    vocale = ["a", "e", "i", "o", "u", "A", "E", "I", "O", "U"]

##Initializam contorul de vocale
    total_vocale = 0

##Parcurgem fiecare caracter din numele introdus
    for caracter in nume:

##Verificam daca acel caracter este o vocala
        if caracter in vocale:

##Crestem contorul cu 1 pentru fiecare vocala gasita
            total_vocale = total_vocale + 1

##Returnam numarul total de vocale
    return total_vocale


##Pornim bucla pentru introducerea numelor clientilor
while True:

##Solicitam utilizatorului sa introduca numele unui client
    nume_client = input("Introduceti numele clientului: ")

##Apelam functia pentru a calcula numarul de vocale
    rezultat = numar_vocale(nume_client)

##Afisam numarul de vocale din numele introdus
    print("Numele", nume_client, "contine", rezultat, "vocale.")

##Verificam daca numele introdus nu contine vocale
    if rezultat == 0:

##Afisam mesajul de oprire a programului
        print("Numele introdus nu contine vocale. Programul se opreste.")

##Oprim executarea buclei
        break
