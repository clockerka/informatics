def is_ez_number (x):
    for i in range(2, x):
        if x % i == 0:
            return False
        else:
            return True

def find_next_ez (x):
    y = x + 1
    z = x - 1
    print(is_ez_number(y))
    print(is_ez_number(z))
    while True:
        if is_ez_number(y):
            return y
        elif is_ez_number(z):
            return z
        else:
            y+=1
            z-=1