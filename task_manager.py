# Importing code from the standard library
import json # Convert lists and dictionaries into a text file (in JSON format) and save them.
import os # Read the file only if it exists. if I don't use this, an error will occur
from datetime import datetime # In order to use Date functions

# Defining variables and constants
STATUS = ["Not started", "On going", "Done"]
PRIORITY = ["General", "Right Now", "Later", "If enough time"]
TYPES = ["work", "assignment", "study", "plan", "clubs"]
DURATION = ["30min", "1h", "3h"]
DATA_FILE = "tasks.json"

tasks = []      # a list containing dicts (1 task = 1 dict)
next_id = 1     # to assign numbers


# Save and load file
def save_data():
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump({"next_id": next_id, "tasks": tasks}, f,
                  ensure_ascii=False, indent=2)

def load_data():
    global tasks, next_id
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
        tasks = data["tasks"]
        next_id = data["next_id"]


# function1_input's sub-function
def input_date():
    while True:
        text = input("Due date(YYYY-MM-DD): ").strip()
        try:
            datetime.strptime(text, "%Y-%m-%d")  # in order to exclude things → 2026-02-30(it dosen't exist)
            return text
        except ValueError:
            print("Error: The date does not exist or the format is incorrect.")

# select one by entering its number.
def choose_one(name, options, default=""):
    print(name + ": " + ", ".join(f"{i + 1}.{o}" for i, o in enumerate(options)))
    while True:
        text = input("select(press Enter to skip): ").strip()
        if text == "":   #press enter to use default
            return default
        elif text.isdigit() and 1 <= int(text) <= len(options):
            return options[int(text) - 1]
        print("Error: Enter the given number.")

# able to select multiple items separated by commas
def choose_many(name, options):
    print(name + ": " + ", ".join(f"{i + 1}.{o}" for i, o in enumerate(options)))
    while True:
        text = input("numbers parted by ','(press Enter to skip): ").strip()
        if text == "":   #press Enter to make no selection
            return []
        picks = [p.strip() for p in text.split(",")]
        if all(p.isdigit() and 1 <= int(p) <= len(options) for p in picks):
            result = []
            for p in picks:
                value = options[int(p) - 1]
                if value not in result:      # remove overlap
                    result.append(value)
            return result
        print("Error: wrong number")

# validate numeric input. return None if it is not number
def input_id(message):
    text = input(message).strip()
    if text.isdigit():
        return int(text)
    print("Error: please enter number")
    return None

# find & return a single task by its ID
def find_task(task_id):
    for t in tasks:
        if t["id"] == task_id:
            return t
    return None

# Enter number -> return corresponding task as a dict
# if not found -> None
def pick_task(message):
    if not tasks:
        print("No saved tasks")
        return None
    show_list_short()
    task_id = input_id(message)
    if task_id is None:
        return None
    task = find_task(task_id)
    if task is None:
        print("Error: no task with that number")
    return task

# function2_output related sub-function
def show_list_short():
    for t in tasks:
        print(f"[{t['id']}] {t['title']} ({t['status']})")


def print_task_line(t):
    print(f"[{t['id']}] {t['title']} | {t['status']} | due date {t['due']} | "
          f"priority {t['priority'] or '-'} | "
          f"types {', '.join(t['types']) or '-'} | "
          f"duration {t['duration'] or '-'} | memo {t['memo'] or '-'}")


# Function1_enter data
def add_task():
    global next_id
    title = input("Task name(essential): ").strip()
    if title == "":
        print("Error: task name is essential")
        return
    status = choose_one("task state", STATUS, default="Not started")
    due = input_date()
    priority = choose_one("priority", PRIORITY)
    types = choose_many("task type", TYPES)
    duration = choose_one("duration", DURATION)
    memo = input("memo(choice): ").strip()

    tasks.append({"id": next_id, "title": title, "status": status,
                  "due": due, "priority": priority, "types": types,
                  "duration": duration, "memo": memo})
    print(f"Posted(number{next_id})")
    next_id += 1
    save_data()

# Function2-Output
def get_due(t):
    return t["due"]
def show_tasks():
    if not tasks:
        print("no posted tasks")
        return
    print("1.All tasks  2.Checklist  3.Calender")
    mode = input("select: ").strip()

    if mode == "1":
        for t in tasks:
            print_task_line(t)
    elif mode == "2":
        count = 0
        for t in tasks:
            if t["status"] != "Done":        # Exclude 'done' state
                print(f"[ ] {t['title']}")
                count += 1
        if count == 0:
            print("Nothing left to do")
    elif mode == "3":
        for t in sorted(tasks, key=get_due):   # Ascending order
            print(f"{t['due']}  {t['title']}")
    else:
        print("Error: Please select from given number")


# Function3-change the status
def change_status():
    task = pick_task("Enter number for status change: ")
    if task is None:
        return
    task["status"] = choose_one("New state", STATUS, default=task["status"])
    save_data()
    print(f"'{task['title']}' State: {task['status']} (Saved)")


# Function4-delete task
def delete_task():
    task = pick_task("Enter number for delete: ")
    if task is None:
        return
    answer = input(f"Are you sure you want to delete'{task['title']}'?(y/n): ").strip().lower()
    if answer == "y":
        tasks.remove(task)
        save_data()
        print("Deleted")
    else:
        print("Canceled")


# Function5: edit memo
def edit_memo():
    task = pick_task("Enter number to edit memo: ")
    if task is None:
        return
    print(f"Memo(now): {task['memo'] or '-'}")
    task["memo"] = input("Memo(new): ").strip()
    save_data()
    print("Edited")

# Main Server
def main():
    load_data()
    while True:     # Repet until 0 is entered.
        print("\n===== Task Management =====")
        print("1.Task Input  2.Output  3.change Status  4.Delete  5.Edit memo  0.Exit")
        menu = input("Select what to do: ").strip()
        if menu == "1":
            add_task()
        elif menu == "2":
            show_tasks()
        elif menu == "3":
            change_status()
        elif menu == "4":
            delete_task()
        elif menu == "5":
            edit_memo()
        elif menu == "0":
            print("Ending task manager")
            break
        else:
            print("Error. Try again")

main()