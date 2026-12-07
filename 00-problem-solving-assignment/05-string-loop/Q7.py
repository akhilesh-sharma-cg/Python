n = input()
count = 0

for i in range(len(n)):
    if n[i] in "aeiou":
        count += 1

print(count)