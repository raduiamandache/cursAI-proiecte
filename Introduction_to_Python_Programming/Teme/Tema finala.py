
# Functie pentru determinarea statutului clientului
def determina_statut(total_cheltuit, numar_achizitii):
    if total_cheltuit > 100000 and numar_achizitii > 10:
        return "VIP"
    else:
        return "STANDARD"


##Introducerea si verificarea numelui complet
while True:
    nume_complet = input("Introduceti numele si prenumele utilizatorului: ").strip()

    if " " in nume_complet and len(nume_complet.split()) >= 2:
        cuvinte = nume_complet.split()
        prenume = cuvinte[0]
        nume = " ".join(cuvinte[1:])
        break
    else:
        print("Numele nu a fost introdus corect. Introduceti cel putin doua cuvinte.")

##Introducerea numarului de achizitii din ultimul an
while True:
    numar_text = input("Introduceti numarul de achizitii din ultimul an: ").strip()

    if numar_text.isdigit() and int(numar_text) > 0:
        numar_achizitii = int(numar_text)
        break
    else:
        print("Introduceti un numar intreg pozitiv de achizitii.")

##Calcularea sumei totale si numararea achizitiilor peste 10000 lei
total_cheltuit = 0
achizitii_peste_10000 = 0

for i in range(1, numar_achizitii + 1):
    while True:
        suma_text = input(f"Introduceti suma pentru achizitia {i}: ").strip()
        suma_text = suma_text.replace(",", ".")

        if suma_text.replace(".", "", 1).isdigit() and float(suma_text) > 0:
            suma_achizitie = float(suma_text)
            break
        else:
            print("Introduceti o suma valida, mai mare decat 0.")

    total_cheltuit += suma_achizitie

    if suma_achizitie > 10000:
        achizitii_peste_10000 += 1

##Determinarea statutului clientului folosind functia separata
statut = determina_statut(total_cheltuit, numar_achizitii)

##Stabilirea reducerii pentru urmatoarea achizitie
if statut == "VIP":
    procent_reducere = 10
else:
    procent_reducere = 5

##Afisarea informatiilor despre client
print(f"\nStimate {prenume}, ati cheltuit in total {total_cheltuit:.2f} lei,")
print(f"dintre care {achizitii_peste_10000} achizitii au fost peste 10000 lei.")
print(f"Utilizatorul {prenume} {nume} are statut de utilizator {statut}.")
print(f"Reducerea pentru urmatoarea achizitie este de {procent_reducere}%.")

##Introducerea pretului unui articol nou
while True:
    pret_text = input(f"\nStimate {prenume}, introduceti pretul articolului dorit: ").strip()
    pret_text = pret_text.replace(",", ".")

    if pret_text.replace(".", "", 1).isdigit() and float(pret_text) > 0:
        pret_articol = float(pret_text)
        break
    else:
        print("Introduceti un pret valid, mai mare decat 0.")

##Calcularea valorii reducerii si a pretului final
valoare_reducere = pret_articol * procent_reducere / 100
pret_final = pret_articol - valoare_reducere

print(f"Valoarea reducerii este de {valoare_reducere:.2f} lei.")
print(f"Pretul articolului cu reducere este: {pret_final:.2f} lei.")
