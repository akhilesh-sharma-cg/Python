students = {'Asha': 82, 'Ravi': 95, 'Mina': 88}
highest_student = max(students, key=students.get)
print(highest_student, students[highest_student])
