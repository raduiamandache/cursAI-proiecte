
##example 1
# import random

# numar_calculator = random.randint(1, 10)
# numar_utilizator = int(input("Enter number? "))

# print("Your number", numar_utilizator)
# print("Computer number", numar_calculator)

# print("Hit:", numar_utilizator == numar_calculator)

##example 2
# from random import randint

# numar_calculator = randint(1, 10)
# numar_utilizator = int(input("Enter number? "))

# while numar_utilizator != numar_calculator:
#     print("Your number", numar_utilizator)
#     print("Computer number", numar_calculator)
#     print("Hit: False")

#     numar_utilizator = int(input("Try again: "))

# print("Your number", numar_utilizator)
# print("Computer number", numar_calculator)
# print("Hit: True")
# print("Felicitari! Ai ghicit numarul!")

##example 3

# from random import randint

# numar_calculator = randint(1, 10)
# incercari = 0

# while incercari < 3:
#     numar_utilizator = int(input("Enter number? "))
#     incercari += 1

#     if numar_utilizator == numar_calculator:
#         print("Hit: True")
#         print("Felicitari! Ai ghicit numarul!")
#         break
#     else:
#         print("Hit: False")
#         print("Mai incearca!")

# if numar_utilizator != numar_calculator:
#     print("Ai pierdut! Ai epuizat cele 3 incercari.")
#     print("Numarul calculatorului era:", numar_calculator)


##Example 4


# numar = 1
# while numar <= 100:

#     if numar % 7 == 0 or "7" in str(numar):
#         print("BOLTZ", end=" ")
#     else:
#         print(numar, end=" ")

#     numar += 1

##Exemple 5

for numar in range (1, 100):

    if numar % 7 == 0 or "7" in str(numar):
        print("BOLTZ", end=" ")
    else:
        print(numar, end=" ")

