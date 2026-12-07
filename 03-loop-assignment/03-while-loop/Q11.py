i = 65

row = 1

while row <= 5:
    j = 0

    while j < row:
        print(chr(i + j), end=" ")
        j += 1

    print()
    row += 1