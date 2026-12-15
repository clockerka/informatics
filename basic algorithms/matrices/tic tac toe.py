mas = [[' ' for _ in range(3)] for _ in range(3)]

def check_win():
    for i in range(3):
        if mas[i][0] == mas[i][1] == mas[i][2] != ' ':
            return True
        if mas[0][i] == mas[1][i] == mas[2][i] != ' ':
            return True
    if mas[0][0] == mas[1][1] == mas[2][2] != ' ':
        return True
    if mas[0][2] == mas[1][1] == mas[2][0] != ' ':
        return True
    return False
def print_board():
    for i in range(len(mas)):
        for j in range(len(mas)):
            print('.',mas[i][j], end=' ')
        print()
while True:
    print('ходят крестики. напишите, куда вы ходите (индексы от 0 до 2)')
    x = int(input('в какой строчке будет стоять крестик? '))
    y = int(input('в каком столбце будет стоять крестик? '))
    if mas[x][y] == ' ':
        mas[x][y] = 'X'
    print_board()
    print('ходят нолики. напишите, куда вы ходите (индексы от 0 до 2)')
    x = int(input('в какой строчке будет стоять нолик? '))
    y = int(input('в каком столбце будет стоять нолик? '))
    if mas[x][y] == ' ':
        mas[x][y] = '0'
        print_board()
    else:
        print('это место уже занято... вы пропускаете ход, потому что вы - балбеес.')
    if check_win():
        print('крестики победили!')
        break