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


def antitransponitionidklol67 (mas):
    n = len(mas)
    for i in range(n):
        for j in range(n - i - 1):
            mas[i][j], mas[n - j - 1][n - i - 1] = mas[n - j - 1][n - i - 1], mas[i][j]
    for i in range(len(mas)):
        for j in range(len(mas)):
            print(mas[i][j], end=' ')
        print()
    return mas