def print_student_summary(student):
    print("Name:", student["name"])
    print("Course:", student["course"])
    print("Status:", student["status"])

student = {
    "name": "Badhri",
    "course": "Python Basics",
    "status": "In Progress"
}

print_student_summary(student)