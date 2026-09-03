def student_average(scores):
    average = sum(scores) / len(scores)
    return average
def get_grade(average):
    if average >= 70:
      return "A"
    elif average >= 60:
        return "B"
    elif average >= 50:
        return "C"
    elif average >= 45:
        return "D"
    else:
        return "F"         
def student_report(name, scores):
    total = sum(scores)
    average = student_average(scores)
    grade = get_grade(average)
    return f"Name: {name}\nScores: {scores}\nTotal: {total}\nAverage: {average:.2f}\nGrade: {grade}"
students = {
    "Zehna": [78, 85, 69],
    "David": [55, 62, 58],
    "Sarah": [91, 88, 95],
    "John": [40, 45, 38],
    "Mary": [70, 73, 68]
}
for name, scores in students.items():
    # print(student_report(name, scores))
    highest_average = 0
top_student = ""
for name, scores in students.items():
    average = student_average(scores)
    if average > highest_average:
        highest_average = average
        top_student = name
# print(f"Top_student: {top_student}\nAverage: {highest_average:.2f}")
passed_students = []
for name, scores in students.items():
    average = student_average(scores)
    if average >= 45:
        passed_students.append(name) 
# print(f"Passed_students: {passed_students}")
failed_students = []
for name, scores in students.items():
    average = student_average(scores)
    if average < 45:
        failed_students.append(name)
# print(f"Failed_students: {failed_students}")
# search_name = input("Enter student name:")
# if search_name in students:
#     print(student_report(search_name, students[search_name]))
# else:
#     print("Student not found")
while True:
    print("\n1. Students name")
    print("2. Student information")
    print("3. Top_student")
    print("4. Passed students")
    print("5. Failed student")
    print("6. Exit")
    choice = input("Enter your choice: ")
    if choice == '1':
        print("Showing all students...")
        for name, scores in students.items():
            print(name)
    elif choice == '2':
        while True:
            student_name = input("Search for student name: ")
            if student_name in students:
                print(student_report(student_name, students[student_name]))
                break 
            else:
                print("Student not found") 
    elif choice == '3':
        print(f"Top_student: {top_student}\nAverage: {highest_average:.2f}") 
    elif choice == '4':
        print(f"Passed_students: {passed_students}")
    elif choice == '5':
        print(f"Failed_students: {failed_students}")
    elif choice == '6':
        print("Goodbye")
        break
    else:
        print("Invalid input")