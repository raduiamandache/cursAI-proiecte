"""Teste automate pentru proiectul final. Rulare: python3 -m unittest -v"""

import unittest
from datetime import datetime

from person import Person
from employee import Employee
from freelancer import Freelancer
from contract_employee import ContractEmployee
from product import Product
from user import User
from standard_user import StandardUser
from main import add_new_product, buy_product, register_user, create_initial_products


class TestFinalProject(unittest.TestCase):
    def test_person_is_abstract(self):
        with self.assertRaises(TypeError):
            Person("Ana", "ana@example.com", "Bucuresti")

    def test_inheritance_and_polymorphism(self):
        user = User("Ana", "ana@example.com", "070", "Bucuresti")
        contract = ContractEmployee("Paul", "paul@example.com", 2500, "Cluj", "2027-01-01")
        freelancer = Freelancer("Mara", "mara@example.com", 4000, "Iasi", 3)
        self.assertIsInstance(user, Person)
        self.assertIsInstance(contract, Employee)
        self.assertIn("Utilizator", user.display_info())
        self.assertIn("contract", contract.display_info())
        self.assertIn("Freelancer", freelancer.display_info())

    def test_person_email_getter_setter(self):
        user = User("Ana", "ana@example.com", "070", "Bucuresti")
        self.assertTrue(user.check_email())
        user.set_email("nou@example.com")
        self.assertEqual(user.get_email(), "nou@example.com")
        with self.assertRaises(ValueError):
            user.set_email("invalida")
        self.assertEqual(user.get_email(), "nou@example.com")

    def test_invalid_email_registration(self):
        users = set()
        self.assertIsNone(register_user(users, "Ana", "invalid", "070", "Bucuresti", "123"))
        self.assertEqual(len(users), 0)

    def test_duplicate_email_registration(self):
        users = set()
        self.assertIsNotNone(register_user(users, "Ana", "ana@example.com", "070", "Bucuresti", "123"))
        self.assertIsNone(register_user(users, "Altul", "ana@example.com", "070", "Bucuresti", "123"))
        self.assertEqual(len(users), 1)

    def test_login_no_password(self):
        user = User("Ana", "ana@example.com", "070", "Bucuresti")
        self.assertFalse(user.check_login("ana@example.com", "123"))
        self.assertFalse(user.is_logged_in())

    def test_login_password_check_and_logout(self):
        user = User("Ana", "ana@example.com", "070", "Bucuresti")
        user.set_password("abc")
        self.assertFalse(user.check_login("other@example.com", "abc"))
        self.assertFalse(user.check_login("ana@example.com", "gresit"))
        self.assertTrue(user.check_login("ana@example.com", "abc"))
        self.assertTrue(user.is_logged_in())
        user.logout()
        self.assertFalse(user.is_logged_in())

    def test_login_resets_on_bad_password(self):
        user = User("Ana", "ana@example.com", "070", "Bucuresti")
        user.set_password("abc")
        self.assertTrue(user.check_login("ana@example.com", "abc"))
        self.assertFalse(user.check_login("ana@example.com", "wrong"))
        self.assertFalse(user.is_logged_in())

    def test_get_set_address(self):
        user = User("Ana", "ana@example.com", "070", "Bucuresti")
        user.set_address("Cluj")
        self.assertEqual(user.get_address(), "Cluj")
        with self.assertRaises(ValueError):
            user.set_address(" ")

    def test_product_get_set_price_description(self):
        product = Product("Laptop", 1200, 10, "model")
        self.assertEqual(product.get_price(), 1200)
        product.set_price(1300)
        product.set_description("model nou")
        self.assertEqual(product.get_price(), 1300)
        self.assertEqual(product.get_description(), "model nou")

    def test_product_quantity_strictly_over_ten(self):
        product = Product("Mouse", 10, 10, "mouse")
        self.assertFalse(product.check_quantity())
        product.set_quantity(11)
        self.assertTrue(product.check_quantity())

    def test_invalid_product_values(self):
        for bad_price in [-1, float("nan"), "abc"]:
            with self.subTest(price=bad_price), self.assertRaises(ValueError):
                Product("Test", bad_price, 10, "descriere")
        for bad_stock in [-3, 2.5, True]:
            with self.subTest(stock=bad_stock), self.assertRaises(ValueError):
                Product("Test", 20, bad_stock, "descriere")

    def test_initial_products_skip_invalid_text_price(self):
        products = create_initial_products()
        self.assertEqual(len(products), 5)
        self.assertEqual([p.name for p in products],
                         ["Laptop", "Mouse", "Tastatura", "Monitor", "Casti"])
        self.assertFalse(any(p.name == "Mouse invalid" for p in products))

    def test_product_add_new_and_invalid(self):
        products = [Product("Laptop", 100, 11, "description")]
        self.assertIsNotNone(add_new_product(products, "Mouse", "50", 12, "mouse"))
        self.assertIsNone(add_new_product(products, "mouse", 50, 1, "duplicat"))
        self.assertIsNone(add_new_product(products, "Nou", "abc", 1, "pret"))
        self.assertIsNone(add_new_product(products, "Nou", 100, -3, "stoc"))
        self.assertEqual(len(products), 2)

    def test_purchase_updates_stock_and_history(self):
        user = User("Ana", "ana@example.com", "070", "Bucuresti")
        product = Product("Laptop", 1500, 7, "model")
        user.add_product(product, 2)
        user.add_product(product, 1)
        self.assertEqual(user.shopping_history[product], 3)
        self.assertEqual(product.quantity, 4)
        self.assertEqual(user.total_spent(), 4500)

    def test_purchase_historical_price_snapshot(self):
        user = User("Ana", "ana@example.com", "070", "Bucuresti")
        product = Product("Laptop", 100, 7, "model")
        user.add_product(product, 2)
        product.set_price(200)
        self.assertEqual(user.total_spent(), 200)
        user.add_product(product, 1)
        self.assertEqual(user.total_spent(), 400)

    def test_purchase_invalid_quantities(self):
        user = User("Ana", "ana@example.com", "070", "Bucuresti")
        product = Product("Mouse", 60, 5, "mouse")
        for quantity in [0, -1, 1.5, True, 6]:
            with self.subTest(quantity=quantity), self.assertRaises(ValueError):
                user.add_product(product, quantity)
        self.assertEqual(product.quantity, 5)
        self.assertEqual(user.total_spent(), 0)

    def test_purchase_requires_login_in_main(self):
        user = User("Ana", "ana@example.com", "070", "Bucuresti")
        product = Product("Mouse", 60, 5, "mouse")
        self.assertFalse(buy_product(user, product, 1))
        self.assertEqual(product.quantity, 5)
        user.set_password("abc")
        user.check_login("ana@example.com", "abc")
        self.assertTrue(buy_product(user, product, 1))
        self.assertEqual(product.quantity, 4)

    def test_standard_user_discount_below_threshold(self):
        user = StandardUser("Ana", "ana@example.com", "070", "Bucuresti")
        product = Product("Laptop", 100, 100, "model")
        user.add_product(product, 99)
        self.assertEqual(user.total_spent(), 9900)
        self.assertEqual(user.get_discount_percentage(), 5)
        self.assertEqual(user.calculate_discount(), 495)

    def test_standard_user_discount_exactly_10000(self):
        user = StandardUser("Ana", "ana@example.com", "070", "Bucuresti")
        product = Product("Laptop", 100, 101, "model")
        user.add_product(product, 100)
        self.assertEqual(user.get_discount_percentage(), 5)
        self.assertEqual(user.total_after_discount(), 9500)
        user.add_product(product, 1)
        self.assertEqual(user.get_discount_percentage(), 10)
        self.assertAlmostEqual(user.calculate_discount(), 1010)

    def test_employee_salary_bonus(self):
        employee = ContractEmployee("Alex", "alex@example.com", 4000, "Bucuresti", "2028-01-01")
        employee.increase_salary(50)
        self.assertEqual(employee.get_salary(), 6000)
        with self.assertRaises(ValueError):
            employee.increase_salary(-10)

    def test_bonus_is_separate_from_salary(self):
        employee = ContractEmployee("Alex", "alex@example.com", 4000, "Bucuresti", "2028-01-01")
        self.assertEqual(employee.award_bonus(50), 2000)
        self.assertEqual(employee.get_salary(), 4000)
        self.assertEqual(employee.get_bonus(), 2000)
        self.assertEqual(employee.get_total_payment(), 6000)
        with self.assertRaises(ValueError):
            employee.award_bonus(-5)

    def test_employee_checkin_checkout_hours(self):
        employee = ContractEmployee("Alex", "alex@example.com", 4000, "Bucuresti", "2028-01-01")
        employee.checkin(datetime(2026, 1, 1, 8, 30))
        self.assertEqual(employee.checkout(datetime(2026, 1, 1, 16, 0)), 7.5)
        employee.checkin(datetime(2026, 1, 2, 9, 0))
        employee.checkout(datetime(2026, 1, 2, 11, 0))
        self.assertEqual(employee.get_working_hours(), 9.5)

    def test_double_checkin_invalid(self):
        employee = ContractEmployee("Alex", "alex@example.com", 4000, "Bucuresti", "2028-01-01")
        employee.checkin(datetime(2026, 1, 1, 8, 0))
        with self.assertRaises(ValueError):
            employee.checkin(datetime(2026, 1, 1, 9, 0))

    def test_checkout_without_checkin(self):
        employee = ContractEmployee("Alex", "alex@example.com", 4000, "Bucuresti", "2028-01-01")
        with self.assertRaises(ValueError):
            employee.checkout(datetime(2026, 1, 1, 16, 0))

    def test_checkout_before_checkin(self):
        employee = ContractEmployee("Alex", "alex@example.com", 4000, "Bucuresti", "2028-01-01")
        employee.checkin(datetime(2026, 1, 1, 16, 0))
        with self.assertRaises(ValueError):
            employee.checkout(datetime(2026, 1, 1, 9, 0))
        self.assertEqual(employee.get_working_hours(), 0)
        self.assertEqual(employee.checkout(datetime(2026, 1, 1, 17, 0)), 1)

    def test_employee_with_most_hours(self):
        a = ContractEmployee("Alex", "alex@example.com", 4000, "Bucuresti", "2028")
        b = Freelancer("Maria", "maria@example.com", 3000, "Bucuresti", 4)
        a.checkin(datetime(2026, 1, 1, 9))
        a.checkout(datetime(2026, 1, 1, 16))
        b.checkin(datetime(2026, 1, 1, 8))
        b.checkout(datetime(2026, 1, 1, 18))
        top = max({a, b}, key=lambda e: e.get_working_hours())
        self.assertIs(top, b)
        top.award_bonus(50)
        self.assertEqual(b.get_salary(), 3000)
        self.assertEqual(b.get_bonus(), 1500)
        self.assertEqual(b.get_total_payment(), 4500)

    def test_freelancer_project_count_invalid(self):
        with self.assertRaises(ValueError):
            Freelancer("Ana", "ana@example.com", 3000, "Bucuresti", -1)


if __name__ == "__main__":
    unittest.main()
