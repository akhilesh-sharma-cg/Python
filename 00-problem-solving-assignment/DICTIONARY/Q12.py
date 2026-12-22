students = {
    "Aisha": {"Maths": 85, "Science": 96, "English": 78},
    "Rahul": {"Maths": 62, "Science": 58, "English": 70},
    "Meena": {"Maths": 95, "Science": 92, "English": 98}
}
heightest=0
for key,value in students.items():
    total=0
    for  ke,va in value.items():
        total+=va
    print(key,total)    
if total>heightest:
    heightest=total
    print("HEIGHEST MARKS:",key,heightest)
