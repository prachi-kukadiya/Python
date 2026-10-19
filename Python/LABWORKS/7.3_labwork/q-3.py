students = [
    {"id": 1, "name": "Alice", "marks": 85},
    {"id": 2, "name": "Bob", "marks": 78}
]

search_id=int(input("enter student id to search :"))

found=False

for student in students:
    if student["id"]==search_id:
        print("student found")
        print("ID :",student["id"])
        print("Name :",student["name"])
        print("Marks :",student["marks"])
        found=True

if not found:
     print("student with this id not found")