from random import randint
mas = [0] * 3
for i in range (len(mas)):
    mas[i] = [0] * 9
print(mas)
for m in range(len(mas)):
    for j in range(len(mas[m])):
        k = randint(0, 99)
        mas[m][j] = k
print(mas)

def dinastiyaaaaaaaperviymillion(mas):
    lst = [0]*len(mas[0])
    for i in range (1, len(mas), 1):
        max_el = mas[0][0]
        for j in range (len(mas)):
            if mas[j][i] > max_el:
                max_el = mas[j][i]
        lst[j] = max_el
    return lst