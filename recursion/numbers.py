def numbers(n):
    if n==1:
        print(1)
    else:
        print(n)
        numbers(n-1)

numbers(5)

def numbers_again(n):
    if n==1:
        print(n)
    else:
        numbers_again(n-1)
        print(n)

numbers_again(5)