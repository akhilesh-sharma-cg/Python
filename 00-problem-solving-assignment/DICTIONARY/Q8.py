employee_salaries = {
    "purva": 50000,
    "Priya": 75000,
    "akhilesh": 2000,
    "smit": 9000,
    "Simran": 90000,
}
count=1
for key,value in employee_salaries.items():
 
    if value>=40000:
        print(value,count)
        count+=1