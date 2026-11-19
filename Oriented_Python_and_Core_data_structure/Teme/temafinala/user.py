from person import Person
from product import Product


class User(Person):
    def __init__(self, name, email, phone, address):
        super().__init__(name, email, address)
        self.phone = phone                  # public
        self.shopping_history = {}          # {obiect_Product: numar_bucati}
        self._purchase_values = {}          # pretul platit se pastreaza la data achizitiei

    def add_product(self, product, quantity):
        if not isinstance(product, Product):
            raise TypeError("Produsul trebuie sa fie un obiect Product.")
        if isinstance(quantity, bool) or not isinstance(quantity, int) or quantity <= 0:
            raise ValueError("Cantitatea achizitionata trebuie sa fie un intreg pozitiv.")
        if product.quantity < quantity:
            raise ValueError(f"Stoc insuficient pentru {product.name}.")

        # Salvam cantitatea in istoric, calculam suma si actualizam stocul.
        self.shopping_history[product] = self.shopping_history.get(product, 0) + quantity
        self._purchase_values[product] = (
            self._purchase_values.get(product, 0.0) + product.get_price() * quantity
        )
        product.quantity -= quantity

    def total_spent(self):
        # Preturile sunt memorate la achizitie; schimbarea ulterioara
        # a pretului produsului nu schimba istoricul cheltuielilor.
        return sum(self._purchase_values.values())

    def display_info(self):
        total_bucati = sum(self.shopping_history.values())
        return (f"Utilizator: {self.name} | email: {self.get_email()} | "
                f"telefon: {self.phone} | bucati: {total_bucati} | "
                f"cheltuit: {self.total_spent():.2f} lei")
