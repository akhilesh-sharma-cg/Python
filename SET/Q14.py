group1 = input()
group2 = input()
unique_participants = set(group1) | set(group2)
print(len(unique_participants))
