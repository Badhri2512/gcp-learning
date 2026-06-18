import json

with open("learning_profile.json", "r") as file:
    profile = json.load(file)

profile["progress"]["current_day"] = 7

with open("learning_profile.json", "w") as file:
    json.dump(profile, file, indent=4)

print("learning_profile.json updated successfully")