def fibonacci_chislo_potuzhno(n):
    alabuga = 1
    x = 1
    y = 1
    while alabuga != n:
        x, y = y, x + y
        alabuga = alabuga + 1
    return x