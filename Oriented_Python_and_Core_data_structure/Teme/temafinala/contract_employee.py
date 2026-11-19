from employee import Employee


class ContractEmployee(Employee):
    def __init__(self, name, email, salary, address, contract_expiration_date):
        super().__init__(name, email, salary, address)
        if not isinstance(contract_expiration_date, str) or not contract_expiration_date.strip():
            raise ValueError("Data expirarii contractului trebuie sa fie un text.")
        self.contract_expiration_date = contract_expiration_date

    def display_info(self):
        return (f"Angajat cu contract: {self.name} | email: {self.get_email()} | "
                f"salariu: {self.get_salary():.2f} lei | "
                f"ore: {self.get_working_hours():.2f} | "
                f"contract pana la: {self.contract_expiration_date}")
