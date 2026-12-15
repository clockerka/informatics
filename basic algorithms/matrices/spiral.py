from random import randint
mas = [0] * 4
for i in range (len(mas)):
    mas[i] = [0] * 4
print(mas)
for m in range(len(mas)):
    for j in range(len(mas[m])):
        k = randint(0, 99)
        mas[m][j] = k

print(mas)


def spiral (mas):
    for i in range(len(mas)):
        for j in range(len(mas)):
            for z in range(len(mas)):
                for n in range(len(mas)):
                    for b in range(len(mas)):
                        mas[i][i] = i
                    mas[i][j] = i
                mas[z][i] = i
    return mas