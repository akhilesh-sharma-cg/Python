a = set(input().split())
b = set(input().split())
c = set(input().split())

result = (a & b) | (b & c) | (a & c)

result = result - (a & b & c)

print(result)