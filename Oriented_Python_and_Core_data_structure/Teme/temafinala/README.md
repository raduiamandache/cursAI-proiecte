# Proiect final - Sistem OOP avansat pentru vanzari online

**Curs:** Object-Oriented Python and Core Data Structures  
**Tema:** Proiectul final din PDF-ul `Proiect_final__Sistem_OOP_avansat_pentru_vanzari_online_103332.pdf`

## 1. Structura proiectului

```text
Proiect_Final_OOP_Alex/
    main.py
    person.py
    employee.py
    contract_employee.py
    freelancer.py
    user.py
    standard_user.py
    product.py
    test_project.py
    output_exemplu.txt
    README.md
```

Toate fisierele `.py` trebuie pastrate **in acelasi folder**. Importurile din `main.py` functioneaza pe baza acestor nume. Nu redenumi fisierele in `01.tema.py` etc.

## 2. Rularea in VS Code pe Mac

1. Descarca si dezarhiveaza arhiva ZIP.
2. Deschide VS Code > **File > Open Folder** si alege folderul `Proiect_Final_OOP_Alex`.
3. Deschide terminalul din VS Code si ruleaza:

```bash
python3 main.py
```

Optiunea de a introduce **un produs si un utilizator noi de la tastatura**:

```bash
python3 main.py --interactive
```

Testele automate (nu necesita introducerea de date):

```bash
python3 -m unittest -v
```

`output_exemplu.txt` contine rezultatul executiei obisnuite a lui `main.py`.

## 3. Asocierea cerintelor cu codul

| Cerinta din PDF | Fisier / implementare |
|---|---|
| Clasa abstracta Person cu `name`, `_email`, `__password`, `_address`, `__login` | `person.py` |
| Verificare e-mail, parola si autentificare | `check_email()`, `set_password()`, `check_login()` |
| Angajat cu salariu privat si ore protejate | `employee.py`: `__salary`, `_working_hours` |
| Majorare salariu, check-in si check-out | `employee.py` |
| Tipuri ContractEmployee si Freelancer | `contract_employee.py`, `freelancer.py` |
| User cu istoric dicționar si suma cheltuita | `user.py` |
| StandardUser: 10% daca totalul > 10000, altfel 5% | `standard_user.py` |
| Product: pret privat, descriere protejata, stoc > 10 | `product.py` |
| Lista produse, set angajati si set utilizatori | `main.py` |
| Inregistrare, autentificare, achizitionare, afisare cont | `main.py` |
| Pontaj, angajat cu cele mai multe ore, bonus 50% | `main.py` |
| Produs nou cu validari si try-except | `main.py`, functia `add_new_product()` |
| Lambda si polimorfism | `main.py` si `display_info()` in clasele derivate |

## 4. Explicatii importante

- **Abstractizare:** `Person(ABC)` are `@abstractmethod display_info`. Nu se poate crea direct un obiect `Person`.
- **Mostenire:** `Employee` si `User` mostenesc `Person`. `ContractEmployee` si `Freelancer` mostenesc `Employee`; `StandardUser` mosteneste `User`.
- **Incapsulare:** `name` si `phone` sunt publice, `_email` si `_description` sunt protejate prin conventie, iar `__password`, `__salary` si `__price` folosesc dubla subliniere (name mangling). Setter-ele valideaza intrarile.
- **Polimorfism:** `display_info()` produce text diferit pentru fiecare tip de persoana.
- **Structuri de date:** `products` este o lista, `users` si `employees` sunt seturi, iar `shopping_history` este un dictionar `{obiect_product: cantitate}`.
- **Lambda:** `max(employees, key=lambda ...)` identifica angajatul cu cele mai multe ore; `sorted(..., key=lambda ...)` ordoneaza afisarea.
- **Exceptii:** programul trateaza intrari eronate, cum ar fi pret negativ, stoc invalid, cantitate insuficienta sau date de autentificare gresite.

## 5. Alegeri de implementare pentru cerinte incomplet precizate

1. **Parola in Person:** PDF-ul cere constructorul `Person(name, email, address)`, dar si campul privat `password`. Pentru a respecta exact constructorul cerut, parola se seteaza ulterior prin `set_password()`.
2. **Pontajul:** PDF-ul nu stabileste reprezentarea orelor. `_working_hours` este numarul total de ore (float). `checkin()` retine ora de inceput; `checkout()` calculeaza orele trecute. Pot fi transmise `datetime` de test pentru rezultate reproducibile; daca lipsesc, se foloseste `datetime.now()`.
3. **Cumpărături:** `shopping_history` stocheaza obiectele `Product` si cantitatile. Sunt retinute separat si preturile *efectiv inregistrate la momentul achizitiei*, pentru a nu modifica retroactiv totalul daca pretul produsului se schimba ulterior. Cumpararea scade stocul.
4. **Reduceri:** PDF-ul nu precizeaza daca reducerile sunt acordate la comenzi viitoare sau la totalul deja cheltuit. Aici `StandardUser.calculate_discount()` calculeaza o **reducere teoretica asupra totalului istoric**, afisata separat. Nu rescrie istoricul cumparaturilor si nu ramburseaza sume.
5. **Bonus 50%:** se acorda prin `award_bonus(50)` angajatului cu cele mai multe ore. Bonusul este inregistrat separat de salariul de baza; `increase_salary()` ramane metoda pentru **majorari permanente**.
6. **Autentificare:** foloseste parole fixe doar pentru *exemplul didactic*, pastrate intr-un atribut privat. Un sistem real ar folosi hashing sigur, o baza de date si sesiuni autentificate; acest exemplu nu este un sistem real de autentificare.
7. **Verificare e-mail:** doar o validare simpla cu `@`, potrivita cerintei didactice, nu validare completa RFC.
8. **Stocul `Product.check_quantity()`:** cerinta proiectului final spune **mai mare de 10**, deci `10` returneaza `False`, iar `11` returneaza `True`. Aceasta difera de Tema 4, unde pragul era „mai mare sau egal cu 10”.

## 6. Exemple verificate

- Ana a cumparat 3 Laptop-uri si 2 Mouse-uri: **10.650 lei**, reducere **10%**.
- Radu a cumparat un Monitor si o Tastatura: **1.080 lei**, reducere **5%**.
- Maria a lucrat **10 ore** (fata de Alex, **8 ore**) si a primit un **bonus de 2.000 lei** (50% din salariul de baza de 4.000 lei). Totalul de plata devine **6.000 lei**, iar salariul de baza nu se modifica.
- La construirea listei initiale, produsul cu pretul `"100ab"` este respins cu `try-except`, fara a opri programul. In continuare, un pret negativ si un stoc negativ sunt respinse la fel.

## 7. Rulare si predare

Pentru predare se trimite arhiva ZIP a acestui folder prin platforma cursului. Testele si explicatiile sunt utile pentru a demonstra corectitudinea proiectului.

## 8. Actualizari dupa feedbackul profesorului la Tema 3

- **Conversii numerice invalide:** atat incarcarea listei initiale, cat si adaugarea produselor ulterioare se fac prin functia `add_new_product`, cu `try-except`. Intrarea `"100ab"` nu creeaza obiectul `Product`; lista continua sa fie populata cu produse valide.
- **Calculul corect al cumparaturilor:** profesorul a cerut la Tema 3 suma `product.price * product.quantity`. In **proiectul final**, cerinta difera: `shopping_history` este un **dictionar de tipul `Product -> cantitate cumparata`**. Calculam `pret_unutar * cantitate_cumparata`, nu `pret * stocul curent`. Retinem valorile la momentul tranzactiei pentru ca un pret schimbat ulterior sa nu modifice retroactiv cheltuielile.
- **Campuri strict conform enuntului:** `Person` are `name`, `_email`, `_address`, `__password`, `__login`; `User` are `phone` si `shopping_history`, fara a dubla atributul e-mail.
- **Bonus versus majorare:** bonusul de 50% se inregistreaza separat fata de salariul de baza; `increase_salary` ramane disponibil pentru modificari ale salariului.
- **Pragul stocului:** `check_quantity()` verifica **strict mai mare decat 10**, asa cum cere proiectul final (spre deosebire de Tema 3).

### Nota privind parolele
Parolele din acest proiect sunt demonstrative, pastrate ca string in atributul privat `__password`, pentru ca scopul cursului este exemplificarea incapsularii. **Nu se foloseste acest cod ca sistem real de autentificare**: in productie se folosesc parole hash-uite si alte masuri de securitate.
