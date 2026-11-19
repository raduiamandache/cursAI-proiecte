
# if 10 > 3:
#     print("10 este mai mare decat 3")

# while 10 > 3:
#     x=input("Introdu un numar: ")
#     print("Ai introdus: ",x)

# while True:
#     nr = int(input("Introdu un numar: "))       
#     if nr % 2 == 0:
#         print("Numarul este par")
#     else:
#         print("Numarul este impar")



luna = int(input("Introdu numarul lunii: "))
if luna == 12 or luna == 1 or luna == 2:
    print("Este iarna")

elif luna == 3 or luna == 4 or luna == 5:
    print("Este primavara")

elif luna == 6 or luna == 7 or luna == 8:
    print("Este vara")

elif luna == 9 or luna == 10 or luna == 11:
    print("Este toamna")

else:
    print("Luna introdusa nu este valida!")
