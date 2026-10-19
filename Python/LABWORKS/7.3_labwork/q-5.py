students = [
    {"id": 1, "name": "Alice", "marks": 85},
    {"id": 2, "name": "Bob", "marks": 78}
]

student_id = int(input("Enter student ID to delete: "))

found = False

for student in students:
    if student["id"] == student_id:
        students.remove(student)
        found = True
        print("Student deleted successfully!")
        break

if not found:
    print("Student not found.")

print("Updated Student List:")

for student in students:
    print(student)