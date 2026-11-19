class Product:
    def __init__(self, name, price, quantity, description):
        self.name = name
        self.__price = 0.0
        self.quantity = int(quantity)
        self._description = description
        if self.quantity < 0:
            raise ValueError("Cantitatea nu poate fi negativa.")
        self.set_price(price)

    def get_price(self):
        return self.__price

    def set_price(self, price):
        # Convertim inainte de verificare; poate aparea ValueError.
        price = float(price)
        if price < 0:
            raise ValueError("Pretul nu poate fi negativ.")
        self.__price = price

    def get_description(self):
        return self._description

    def set_description(self, description):
        self._description = description

    def check_quantity(self):
        return self.quantity >= 10
