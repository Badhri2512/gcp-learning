completed_lessons = int(
    input("Enter number of completed lessons: ")
)

if completed_lessons == 0:
    status = "Not Started"
elif completed_lessons <= 2:
    status = "Beginner"
elif completed_lessons <= 5:
    status = "Learning Well"
else:
    status = "Advanced Beginner"

print("Learning Status:", status)