import json

tasks = [
    {"name": "Study Python", "completed": False},
    {"name": "Learn Linux", "completed": True}
]

with open("tasks.json", "w") as file:
    json.dump(tasks,file)

with open("tasks.json","r") as file:
    loaded_file = json.load(file)

print(loaded_file)