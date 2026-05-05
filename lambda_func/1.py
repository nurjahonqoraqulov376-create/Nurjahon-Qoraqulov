def max_search(a, b, c):
    if a >= b and a >= c:
        return a
    elif b >= a and b >= c:
        return b
    else:
        return c

a = 2
b = 3
c = 4

print("Eng katta son:", max_search(a, b, c))
