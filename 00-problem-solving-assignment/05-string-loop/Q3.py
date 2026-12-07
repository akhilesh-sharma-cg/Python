n = input()

mid = len(n) // 2

first = n[0:mid]
second = n[mid:len(n)]

if first == first[::-1] and second == second[::-1]:
    print("yes")
else:
    print("no")