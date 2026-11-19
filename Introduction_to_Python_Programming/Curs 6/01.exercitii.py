
##Exercitiu 1

# start_date = 2010
# end_date = 2015

# print("******** Allowed years ********")

# for an in range(start_date, end_date + 1):
#     print(an)
# print("******************************")

##Exercitiu 2

# def render(latime, inaltime):

#     print("#" * latime)

#     for i in range(inaltime - 2):
#         print("#" + " " * (latime - 2) + "#")

#     print("#" * latime)

# render(10, 10)

##Exercitiu 3


# a = [3, 7, 1, 9, 2, 4, 5, 12]

# odd = []
# even = []

# for numar in a:

#     if numar % 2 == 0:
#         even.append(numar)

#     else:
#         odd.append(numar)

# print("Odds:")
# print(odd)

# print("Evens:")
# print(even)

##Exercitiu 4

# a = [1, 2, 3]
# b = [4, 5, 6]

# c = []

# for i in range(len(a)):

#     suma = a[i] + b[i]

#     c.append(suma)
# print(a)
# print(b)
# print("suma numerelor este:",c)

##Exercitiu 5


a = [1, 2, 3]
b = [4, 5]

c = []

for i in range(len(b)):

    suma = a[i] + b[i]

    c.append(suma)
print(a)
print(b)
print("suma numerelor este:",c)