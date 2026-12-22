marks = {
    "Math": 88,
    "Science": 92,
    "English": 81,
    "History": 79,
    "Computer Science": 95,
}
total=0
count=1
lowest = 100
heghest=0
for value in marks.values():
    total+=value
    average=total/count
    count+=1
    if value < lowest:
        lowest = value
    if value>heghest:
        heghest=value    
print(total)
print(average)    
print(lowest)
print(heghest)