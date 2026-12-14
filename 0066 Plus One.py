def plus_one(digits):
    itog = 0
    for chislo in digits:
        itog = itog * 10 + chislo
    itog += 1
    result = []
    while itog > 0:
        result.append(itog % 10)
        itog //= 10
    return result[::-1]

print(plus_one([1, 2, 3, 4, 5, 6, 7, 8, 9]))