import json
training_plan = {
 "student_name": "Arun",
 "course": "Python Foundation",
 "days_completed": 5,
 "current_topic": "Dictionaries and JSON"
}
with open("training_plan.json", "w") as file:
 json.dump(training_plan, file, indent=4)
print("training_plan.json created successfully")
