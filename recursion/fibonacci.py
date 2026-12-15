def is_fibonacci(n):
    if n <= 2:
        return 1
    else:
        return is_fibonacci(n - 1) + is_fibonacci(n - 2)