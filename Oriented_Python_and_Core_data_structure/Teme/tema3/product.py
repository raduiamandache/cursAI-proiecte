# Clasa pentru produsele magazinului
class Product:
    def __init__(self, name, price, quantity, description):
        self.name = name
        self.price = float(price)
        self.quantity = int(quantity)
        self.description = description

    def check_quantity(self):
        # Stocul este suficient daca avem cel putin 10 bucati
        return self.quantity >= 10
