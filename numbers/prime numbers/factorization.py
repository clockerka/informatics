def razlozheniye_67 (x):
    spisok = []
    n = 2
    while x > 1:
        if x % n == 0:
            spisok.append(n)
            x = x // n
        else:
            n += 1
    return spisok