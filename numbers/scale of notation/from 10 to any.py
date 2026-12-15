def perevozhuk (n, m):
    ostatochek = [0]
    if n == 0:
        return 0
    while n > 0:
        z = n % m
        ostatochek.append(z)
        n = n // m
    ostatochek.pop(0)
    return ostatochek[::-1]