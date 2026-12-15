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

def aaalabugaaaaa(mas):
    lst = [0]*len(mas)
    for i in range (len(mas)):
        max_el = mas[i][0]
        for j in range (len(mas)):
            if mas[i][j] > max_el:
                max_el = mas[i][j]
        lst[i] = max_el
    return lst