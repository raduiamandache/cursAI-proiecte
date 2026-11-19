from abc import ABC, abstractmethod


class Person(ABC):
    """Clasa abstracta de baza pentru utilizatori si angajati."""

    def __init__(self, name, email, address):
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Numele trebuie sa fie un text nevid.")
        if not isinstance(address, str) or not address.strip():
            raise ValueError("Adresa trebuie sa fie un text nevid.")

        self.name = name                     # public
        self._email = email                  # protected
        self._address = address              # protected
        self.__password = None               # private
        self.__login = False                 # private

    def get_email(self):
        return self._email

    def set_email(self, email):
        if not isinstance(email, str) or not self._valid_email(email):
            raise ValueError("Adresa de e-mail nu este valida.")
        self._email = email
        self.__login = False

    def get_address(self):
        return self._address

    def set_address(self, address):
        if not isinstance(address, str) or not address.strip():
            raise ValueError("Adresa nu poate fi goala.")
        self._address = address

    def _valid_email(self, email):
        # Validare simpla, potrivita exercitiului, nu un validator complet.
        return email.count("@") == 1 and not email.startswith("@") and not email.endswith("@")

    def check_email(self):
        return isinstance(self._email, str) and self._valid_email(self._email)

    def set_password(self, password):
        # Pentru exercitiu. Intr-o aplicatie reala, parola se stocheaza hash-uit.
        if not isinstance(password, str) or not password:
            raise ValueError("Parola trebuie sa fie un text nevid.")
        self.__password = password
        self.__login = False

    def check_login(self, email, password):
        # Autentificarea este posibila doar daca exista o parola setata.
        self.__login = (
            self.check_email()
            and self.__password is not None
            and email == self._email
            and password == self.__password
        )
        return self.__login

    def is_logged_in(self):
        return self.__login

    def logout(self):
        self.__login = False

    @abstractmethod
    def display_info(self):
        pass
