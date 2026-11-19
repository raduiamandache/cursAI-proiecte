from datetime import datetime
from math import isfinite
from person import Person


class Employee(Person):
    """Angajatul are salariu privat si o evidenta a orelor lucrate."""

    def __init__(self, name, email, salary, address):
        super().__init__(name, email, address)
        self.__salary = 0.0                # private: salariul de baza
        self.__bonus = 0.0                 # private: bonusuri distincte de salariu
        self._working_hours = 0.0         # protected, numar total de ore
        self._checkin_time = None         # protected
        self.set_salary(salary)

    def get_salary(self):
        return self.__salary

    def set_salary(self, salary):
        if isinstance(salary, bool) or not isinstance(salary, (int, float)):
            raise ValueError("Salariul trebuie sa fie numeric.")
        if not isfinite(salary) or salary < 0:
            raise ValueError("Salariul trebuie sa fie pozitiv sau zero si finit.")
        self.__salary = float(salary)

    def increase_salary(self, percentage):
        if isinstance(percentage, bool) or not isinstance(percentage, (int, float)):
            raise ValueError("Procentul trebuie sa fie numeric.")
        if not isfinite(percentage) or percentage < 0:
            raise ValueError("Procentul trebuie sa fie pozitiv sau zero.")
        self.__salary += self.__salary * percentage / 100
        return self.__salary

    def award_bonus(self, percentage):
        # Bonusul NU este acelasi lucru cu o majorare permanenta de salariu.
        if isinstance(percentage, bool) or not isinstance(percentage, (int, float)):
            raise ValueError("Procentul bonusului trebuie sa fie numeric.")
        if not isfinite(percentage) or percentage < 0:
            raise ValueError("Procentul bonusului trebuie sa fie pozitiv sau zero.")
        valoare_bonus = self.__salary * percentage / 100
        self.__bonus += valoare_bonus
        return valoare_bonus

    def get_bonus(self):
        return self.__bonus

    def get_total_payment(self):
        return self.__salary + self.__bonus

    def get_working_hours(self):
        return self._working_hours

    def checkin(self, at_time=None):
        if self._checkin_time is not None:
            raise ValueError("Angajatul are deja un check-in activ.")
        if at_time is None:
            at_time = datetime.now()
        if not isinstance(at_time, datetime):
            raise TypeError("Ora de check-in trebuie sa fie datetime.")
        self._checkin_time = at_time

    def checkout(self, at_time=None):
        if self._checkin_time is None:
            raise ValueError("Nu se poate face check-out fara check-in.")
        if at_time is None:
            at_time = datetime.now()
        if not isinstance(at_time, datetime):
            raise TypeError("Ora de check-out trebuie sa fie datetime.")
        if at_time < self._checkin_time:
            raise ValueError("Check-out nu poate fi anterior check-in.")
        ore = (at_time - self._checkin_time).total_seconds() / 3600
        self._working_hours += ore
        self._checkin_time = None
        return ore

    def display_info(self):
        return (f"Angajat: {self.name} | email: {self.get_email()} | "
                f"salariu: {self.get_salary():.2f} lei | "
                f"ore: {self.get_working_hours():.2f}")
