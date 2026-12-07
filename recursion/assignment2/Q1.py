s = 0
p = 1
def func(n):
    global s, p
    if n == 0:
        return s
    lastdigit = n % 10
    if p % 2 == 0:
        s += lastdigit
    p += 1
    return func(n // 10)
print(func(5456155))