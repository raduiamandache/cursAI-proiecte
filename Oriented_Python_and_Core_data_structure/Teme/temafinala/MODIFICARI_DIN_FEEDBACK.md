# Corecturi implementate dupa feedbackul profesorului

1. **Pret introdus gresit (`"100ab"`)**: in `main.py`, `create_initial_products()` apeleaza `add_new_product()`, unde conversia `float(price)` este protejata de `try-except`. Obiectul invalid nu ajunge in `products`; programul continua.
2. **Total cheltuit**: `User.shopping_history` este un dictionar `{Product: cantitate_cumparata}`. La cumparare se calculeaza `product.get_price() * quantity`, iar valoarea este salvata in `_purchase_values`; `total_spent()` insumeaza valorile memorate. Aceasta este adaptarea corecta pentru **cerinta proiectului final**, unde `product.quantity` inseamna **stocul curent**, nu cantitatea cumparata.
3. **E-mail**: `User` nu defineste o copie proprie a campului `email`; mosteneste `_email` si `check_email()` din `Person`.
4. **Bonus 50%**: este inregistrat separat prin `award_bonus(50)`, fara a transforma bonusul intr-o majorare permanenta a salariului de baza.
5. **Validari si teste**: se testeaza pret invalid, cantitate invalida, e-mail invalid, lipsa stocului, check-in/out gresit, pragul de 10.000 lei pentru reducere si pragul de stoc strict > 10.

**Rulare Mac (din folderul proiectului):**

    python3 main.py
    python3 -m unittest -v

Optional, pentru introduceri de la tastatura:

    python3 main.py --interactive
