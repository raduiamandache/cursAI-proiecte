# Tema 1 - Analiza inventarului produselor
# Object-Oriented Python and Core Data Structures

# 1. Cream dictionarul cu produsele si cantitatile vandute.
sales = {
    "Laptop": 15,
    "Mouse": 150,
    "Keyboards": 85,
    "Monitor": 30,
    "USB cables": 200
}


# 2. Functie pentru produsele cu vanzari sub 50 de unitati.
def produse_critice(vanzari):
    critice = []
    for produs, cantitate in vanzari.items():
        if cantitate < 50:
            critice.append(produs)
    return critice


# 3. Functie pentru verificarea cantitatilor negative.
def verifica_date(vanzari):
    valide = True
    for produs, cantitate in vanzari.items():
        if cantitate < 0:
            print("Eroare: produsul", produs, "are o cantitate negativa:", cantitate)
            valide = False
    return valide


print("=== ANALIZA INVENTARULUI ===")

# Verificam datele inainte de a efectua calcule.
if verifica_date(sales):
    # Calculam rezultatele pentru datele primite initial.
    total_initial = sum(sales.values())
    cel_mai_vandut = max(sales, key=sales.get)
    cel_mai_putin_vandut = min(sales, key=sales.get)

    print("\nRezultatele initiale:")
    print("Total produse vandute:", total_initial)
    print("Cel mai vandut produs:", cel_mai_vandut, "-", sales[cel_mai_vandut], "unitati")
    print("Cel mai putin vandut produs:", cel_mai_putin_vandut, "-", sales[cel_mai_putin_vandut], "unitati")

    # Verificam existenta produsului Web camera.
    print("\nVerificare Web camera:")
    if "Web camera" in sales:
        print("Produsul Web camera exista in dictionar.")
    else:
        sales["Web camera"] = 0
        print("Produsul Web camera nu exista. L-am adaugat cu 0 unitati.")

    # Corectam vanzarile produsului Monitor.
    sales["Monitor"] += 5

    # Afisam toate produsele din dictionarul actualizat.
    print("\nDictionarul sales actualizat:")
    for produs, cantitate in sales.items():
        print(produs, "-", cantitate, "unitati")

    # Recalculam rezultatele dupa actualizarea datelor.
    total_final = sum(sales.values())
    cel_mai_vandut_final = max(sales, key=sales.get)
    cel_mai_putin_vandut_final = min(sales, key=sales.get)

    print("\nRezultatele dupa actualizare:")
    print("Total produse vandute:", total_final)
    print("Cel mai vandut produs:", cel_mai_vandut_final, "-", sales[cel_mai_vandut_final], "unitati")
    print("Cel mai putin vandut produs:", cel_mai_putin_vandut_final, "-", sales[cel_mai_putin_vandut_final], "unitati")
    print("Web camera a fost vanduta:", "Da" if sales["Web camera"] > 0 else "Nu")

    # Afisam lista cu produse care au sub 50 de vanzari.
    critice = produse_critice(sales)
    print("\nProduse cu vanzari critice (sub 50 unitati):", critice)

    # Confirmam validitatea datelor dupa actualizare.
    if verifica_date(sales):
        print("Verificare date: toate cantitatile sunt valide (nu exista valori negative).")
else:
    print("Analiza nu poate continua: corectati mai intai datele invalide.")
