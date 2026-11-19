
print(10 % 2)
print(11 % 2)

nr = int(input("Introdu un numar: "))

if nr % 2 == 0:
    print("Numarul este par")
else:
    print("Numarul este impar")

#Operator ternar
print("Numarul este par" if nr % 2 == 0 else "Numarul este impar")
