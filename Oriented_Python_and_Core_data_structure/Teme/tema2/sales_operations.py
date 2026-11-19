# Tema 2 - Modul cu operatii pentru analiza vanzarilor


def validate_sales_data(sales):
    """Verifica daca toate cantitatile sunt intregi, intre 0 si 100000."""
    try:
        if not isinstance(sales, dict):
            print("Eroare: datele vanzarilor trebuie sa fie un dictionar.")
            return False

        for product, quantity in sales.items():
            if not isinstance(product, str) or product == "":
                print("Eroare: numele produsului trebuie sa fie un text nevid.")
                return False
            if type(quantity) != int:
                print("Eroare: cantitatea pentru", product, "trebuie sa fie un numar intreg.")
                return False
            if quantity < 0:
                print("Eroare: produsul", product, "are o cantitate negativa:", quantity)
                return False
            if quantity > 100000:
                print("Eroare: produsul", product, "are o cantitate neobisnuit de mare:", quantity)
                return False
        return True
    except (TypeError, AttributeError) as error:
        print("Eroare la verificarea datelor:", error)
        return False


def total_sold(sales):
    return sum(sales.values())


def most_sold_product(sales):
    if not sales:
        return None
    return max(sales, key=lambda product: sales[product])


def least_sold_product(sales):
    if not sales:
        return None
    return min(sales, key=lambda product: sales[product])


def get_product_sales(sales, product):
    """Returneaza cantitatea; in caz de eroare, afiseaza mesaj si returneaza None."""
    try:
        return sales[product]
    except KeyError:
        print("Produsul", product, "nu exista in dictionar.")
        return None
    except (TypeError, AttributeError):
        print("Eroare: dictionarul sau cheia introdusa nu este valida.")
        return None


def add_missing_product(sales, product):
    if product not in sales:
        sales[product] = 0
        return True
    return False


def add_product_sales(sales, product, quantity):
    """Adauga unitati unui produs existent, fara a modifica datele la eroare."""
    try:
        current = sales[product]
        if type(quantity) != int or quantity < 0:
            print("Eroare: numarul adaugat trebuie sa fie intreg si nenegativ.")
            return False
        if type(current) != int or current + quantity > 100000:
            print("Eroare: actualizarea ar produce o cantitate invalida.")
            return False
        sales[product] = current + quantity
        return True
    except KeyError:
        print("Eroare: produsul", product, "nu exista.")
        return False
    except (TypeError, AttributeError):
        print("Eroare la actualizarea dictionarului.")
        return False


def critical_products(sales):
    # Folosim filter() si lambda, conform cerintei din Tema 2.
    return list(filter(lambda product: sales[product] < 50, sales))
