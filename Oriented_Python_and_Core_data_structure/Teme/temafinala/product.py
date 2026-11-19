from math import isfinite


class Product:
    def __init__(self, name, price, quantity, description):
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Numele produsului nu poate fi gol.")
        self.name = name                  # public
        self.__price = 0.0                # private
        self.quantity = 0                 # public
        self._description = ""            # protected
        self.set_price(price)
        self.set_quantity(quantity)
        self.set_description(description)

    def get_price(self):
        return self.__price

    def set_price(self, price):
        if isinstance(price, bool) or not isinstance(price, (int, float)):
            raise ValueError("Pretul trebuie sa fie numeric.")
        if not isfinite(price) or price < 0:
            raise ValueError("Pretul trebuie sa fie pozitiv sau zero si finit.")
        self.__price = float(price)

    def set_quantity(self, quantity):
        if isinstance(quantity, bool) or not isinstance(quantity, int) or quantity < 0:
            raise ValueError("Cantitatea trebuie sa fie un intreg pozitiv sau zero.")
        self.quantity = quantity

    def get_description(self):
        return self._description

    def set_description(self, description):
        if not isinstance(description, str):
            raise ValueError("Descrierea trebuie sa fie text.")
        self._description = description

    def check_quantity(self):
        # Cerinta finala spune strict MAI MARE decat 10.
        return self.quantity > 10
