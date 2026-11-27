
import json
import sys

def load_tasks():
    try:
        with open("tasks.json","r") as file:
            tasks = json.load(file)
            required_tasks=["id","name","completed"]
            
            if not isinstance(tasks,list):
                sys.exit(1)

            for task in tasks:
                if not isinstance(task, dict):
                    print("Invalid task data: Each task must be a dictionary.")
                    sys.exit(1)

                for key in required_tasks:
                    if key not in task:
                        print("Invalid data\n")
                        sys.exit(1)

                if not isinstance(task["id"],int):
                    print("Invalid data\n")
                    sys.exit(1)

                if not isinstance(task["name"],str):
                    print("Invalid data\n")
                    sys.exit(1)

                if not isinstance(task["completed"],bool):
                    print("Invalid data\n")
                    sys.exit(1)

            return tasks
    except FileNotFoundError:
        print("Unable to load task")
        return[]
    except json.JSONDecodeError:
        print("Unable to load task")
        sys.exit(1)
        
   
        
def save_task():
    with open("tasks.json","w") as file:
        json.dump(tasks,file)

def add_task(task):
        for t in tasks:
            if t["name"].lower() == task.lower():
                print(f"**** {task} already exists ****\n")
                return 
    
        if len(tasks) == 0:
            new_id = 1
        else:
            new_id = max(t["id"] for t in tasks) + 1

        tasks.append({
            "id": new_id,
            "name": task,
            "completed": False
        })
        save_task()
        print(f"Added task {task}\n")


def view_task():
    if len(tasks) == 0:
        print("**** Task Manager is empty ****\n")
        return

    pending_tasks = [task for task in tasks if not task["completed"]]
    completed_tasks = [task for task in tasks if task["completed"]]

    print("\n==== PENDING TASKS ====")

    if len(pending_tasks) == 0:
        print("No pending tasks.")
    else:
        for task in pending_tasks:
            print(f"ID: {task['id']} | {task['name']}")

    print("\n==== COMPLETED TASKS ====")

    if len(completed_tasks) == 0:
        print("No completed tasks.")
    else:
        for task in completed_tasks:
            print(f"ID: {task['id']} | {task['name']}")

    print()

def complete_task(comp):
    for task in tasks:
        if task["id"] == comp:
            if task["completed"]:
                print(f"{comp} is already completed\n")
            else:
                task["completed"] = True
                print(f"Completed the task: {task['name']}\n")
                save_task()
            return

    print(f"**** {comp} was not in tasks ****\n")

def delete_task(delete):
    for task in tasks:
        if task["id"] == delete:
            conf=input((f"Sure about deleting {task['name']} (Y/N): "))
            if conf.lower() == "y":
                tasks.remove(task)
                save_task()
                print(f"Deleted {delete}\n")
               
            elif conf.lower() == "n":
                print(f"{task['name']} not deleted\n")
            else:
                print("Invalid confirmation\n")
            return
    print(f"{delete} was not in tasks.\n")

def edit_task(edit):
    for task in tasks:
            if task["id"] == edit:
                print(f"Task:{task}")
                edit_new=input("Edit the task:")

                if edit_new.strip() == "":
                    print("Task cannot be empty\n")
                    return
                task["name"] = edit_new
                save_task()

                print("Task updated successfully!\n")
                break    
    else:
        print("Invalid ID\n")


tasks=load_tasks()
opt = 0
while opt != 6:
    print("========== TASK MANAGER ==========\n")
    print("Select an option:")
    print("1. Add task\n2. View tasks\n3. Complete task\n4. Delete task\n5. Edit task\n6. Exit\n")

    while True:
        try:
            opt = int(input("Enter your option: "))

            if opt in range(1, 7):
                break
            else:
                print("Please enter an option between 1 and 6.\n")

        except ValueError:
            print("Invalid input. Please enter a number.\n")

    if opt==1:
        new = input("Enter the task: ")
        if new.strip() == "": 
            print("Task cannot be empty\n")
        else:
            add_task(new)

    elif opt==2:
        view_task()

    elif opt==3:
        try:
            comp = int(input("Enter the task ID: "))
            complete_task(comp)
        except ValueError:
            print("Invalid input. Please enter a numerical ID.\n")

    elif opt==4:
        try:
            delete = int(input("Enter the task ID: "))
            delete_task(delete)
        except ValueError:
            print("Invalid input. Please enter a numerical ID.\n")

    elif opt==5:
        try:
            edit=int(input("Enter the Task ID:"))
            edit_task(edit)
        except ValueError:
            print("Invalid input. Please enter a numerical ID.\n")


print("\n==== Exited the Task Manager ====")
