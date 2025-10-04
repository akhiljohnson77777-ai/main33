tup1 = (4, 3, 2, 2, -1, 18)
tup2 = (2, 4, 8, 8, 3, 2, 9)

def product(t):
    result = 1
    for i in t:
        result *= i
    return result

print("Product of tup1:", product(tup1))
print("Product of tup2:", product(tup2))