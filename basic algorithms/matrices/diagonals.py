from random import randint
mas = [0] * 3
for i in range (len(mas)):
    mas[i] = [0] * 3
print(mas)
for m in range(len(mas)):
    for j in range(len(mas)):
        k = randint(0, 99)
        mas[m][j] = k
        print(mas[m][j], end=' ')
        print()



def diagonals (mas):
    glavnaya_giagonal = [0]*len(mas)
    pobochnaya_diagonal = [0]*len(mas)
    for i in range (len(mas)):
        glavnaya_giagonal[i] = mas [i][i]
        pobochnaya_diagonal[i] = mas[i][-(i+1)]
        for m in range(len(mas)):
            for j in range(len(mas)):
                print(mas[m][j], end=' ')
            print()
    return glavnaya_giagonal, pobochnaya_diagonal
def change (mas):
    for i in range (len(mas)):
        mas[i][i], mas[i][-(i+1)] = mas[i][-(i+1)], mas[i][i]
    for m in range(len(mas)):
        for j in range(len(mas)):
            print(mas[m][j], end=' ')
        print()
    return mas
