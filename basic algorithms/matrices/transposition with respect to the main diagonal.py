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


def justtransponitoniguess (mas):
    n = len(mas)
    for i in range(n):
        for j in range(i + 1, n):
            mas[i][j], mas[j][i] = mas[j][i], mas[i][j]
    for i in range(len(mas)):
        for j in range(len(mas)):
            print(mas[i][j], end=' ')
        print()
    return mas