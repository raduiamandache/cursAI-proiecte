# Tema 2 - Refactorizarea programului de analiza a vanzarilor
# Logica principala este separata de functiile din sales_operations.py.

import sales_operations


sales = {
    "Laptop": 15,
    "Mouse": 150,
    "Keyboards": 85,
    "Monitor": 30,
    "USB cables": 200
}


def show_results(sales, title):
    print("\n===", title, "===")
    print("Total produse vandute:", sales_operations.total_sold(sales))

    most = sales_operations.most_sold_product(sales)
    least = sales_operations.least_sold_product(sales)

    if most is not None:
        print("Cel mai vandut produs:", most, "-", sales_operations.get_product_sales(sales, most), "unitati")
        print("Cel mai putin vandut produs:", least, "-", sales_operations.get_product_sales(sales, least), "unitati")
    else:
        print("Nu exista produse in dictionar.")


def main():
    print("=== ANALIZA VANZARILOR - TEMA 2 ===")

    if not sales_operations.validate_sales_data(sales):
        print("Analiza oprita: datele initiale nu sunt valide.")
        return

    # Rezultate pentru datele initiale din Tema 1
    show_results(sales, "REZULTATE INITIALE")

    # Verificam Web camera inainte sa o adaugam
    print("\nVerificare Web camera:")
    web_camera_sales = sales_operations.get_product_sales(sales, "Web camera")
    if web_camera_sales is None:
        if sales_operations.add_missing_product(sales, "Web camera"):
            print("Web camera a fost adaugata cu 0 unitati.")
    else:
        print("Web camera exista deja in dictionar.")

    # Corectam vanzarile produsului Monitor cu 5 unitati
    if not sales_operations.add_product_sales(sales, "Monitor", 5):
        print("Actualizarea a esuat.")
        return

    if not sales_operations.validate_sales_data(sales):
        print("Analiza oprita: date invalide dupa actualizare.")
        return

    print("\n=== DICTIONARUL ACTUALIZAT ===")
    for product, quantity in sales.items():
        print(product, "-", quantity, "unitati")

    show_results(sales, "REZULTATE DUPA ACTUALIZARE")

    web_camera_sales = sales_operations.get_product_sales(sales, "Web camera")
    print("Web camera a fost vanduta:", "Da" if web_camera_sales > 0 else "Nu")

    print("\nProduse cu vanzari critice (sub 50 unitati):")
    print(sales_operations.critical_products(sales))
    print("Verificare date: toate cantitatile sunt valide.")


if __name__ == "__main__":
    main()
