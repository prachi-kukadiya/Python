students = [
    {"id": 1, "name": "Alice", "marks": 85},
    {"id": 2, "name": "Bob", "marks": 78}
]

student_id = int(input("Enter student ID to update: "))

found = False

for student in students:
    if student["id"] == student_id:
        new_marks = int(input("Enter new marks: "))
        student["marks"] = new_marks
        found = True
        print("Marks updated successfully!")
        break


if not found:
    print("Student not found.")

print("Updated Student List:")

for student in students:
    print(student)     