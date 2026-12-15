from random import randint
mas = [0] * 3
for i in range (len(mas)):
    mas[i] = [0] * 3
print(mas)
for m in range(len(mas)):
    for j in range(len(mas)):
        k = randint(0, 99)
        mas[m][j] = k
print(mas)
for i in range (len(mas)):
    for j in range (len(mas)):
        print(mas[i][j], end= ' ')
    print()