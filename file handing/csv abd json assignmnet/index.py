# import csv

# # with open ("students.csv","r",encoding="utf-8",newline="") as file:
# #     result=print(csv.DictReader(file))
# #     for i in result:
# #         print(i["name"]+":",i["marks"])  

# # with open ("products.csv","w",encoding="utf-8",newline="") as file:
# #     result=csv.writer(file)
# #     result.writerows([['name', 'marks'],["Pen", 10], ["Notebook", 50], ["Pencil", 5]])

# with open ("employees.csv","a",encoding="utf-8",newline="") as file:
#     result=csv.writer(file)
#     file.write("\n")
#     result.writerow([103, "Amit"])


# import json
# with open("student.json","r",encoding="utf-8",newline="")as file:
# #     result=json.load(file)
# #     print("name:",result["name"])
#     print("age:",result["age"])
#     print("course:",result["course"])
# import json

# with open('students.json', 'r', encoding='utf-8') as file:
#     student=json.load(file)
# print(student[0]["name"])
# for i in student:
#     if i["marks"]>=80:
#         print(i["name"],i["marks"])

# import csv
# with open("marks.csv","r",encoding="utf-8",newline="")as file:
#     result=csv.DictReader(file)
#     total=0
#     count=0

#     for i in result:
#         total+=int(i["marks"])
#         count+=1
#     print("total:",total)
#     print("average:",total/count)    


# import csv
# with open("students.csv","r",encoding="utf-8",newline="")as file:   
#     result=csv.reader(file)
#     for i in result:
#         print(i) 
#         with open("passed.csv","w",encoding="utf-8",newline="")as file:
#              add=csv.writer(file)
#              add.writerows[marks>=40]
                

# import csv
# with open("students.csv", "r", encoding="utf-8", newline="") as file:
#     result = csv.reader(file)
#     with open("passed.csv", "w", encoding="utf-8", newline="") as output:
#         add = csv.writer(output)
#         header = next(result)
#         add.writerow(header)
#         for i in result:
#             if int(i[1]) >= 40:
#                 add.writerow(i)

# Q8
# import csv
# with open("products.csv", "r", encoding="utf-8", newline="") as file:
#     result = csv.DictReader(file)
# userinput=input("enter a product name you want:")
#     for i in result:
#         i['name']==userinput
#         print(i['name'],i['marks'])

# Q9
import json
with open("students.json","r",encoding="utf-8")as file:
    result=json.load(file)
    for i in result:
         print(i["marks"])    