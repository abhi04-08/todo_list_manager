TASKS_FILE = "tasks.txt"

def load_tasks():
    with open(TASKS_FILE, "r") as file:
        tasks = file.read().splitlines()
    return tasks

def save_tasks(tasks):
    with open(TASKS_FILE, "w") as file:
        for task in tasks:
            file.write(task + "\n")

def view_tasks(tasks):
    if not tasks:
        print("\nNo tasks in your to-do list\n")
    else:
        print("\nYour To-Do List App:")
        for idx, task in enumerate(tasks, start = 1):
            print(f"{idx}. {task}")
        print()

def add_task(tasks):
    task = input("\nEnter the tasks to be added:")
    if task:
        tasks.append(task)
        print("Task is added.")
    else:
        print("Empty no tasks present.")

def remove_tasks(tasks):
    view_tasks(tasks)
    try:
        index = int(input("Enter the task number to remove:"))
        if 1 <= index <= len(tasks):
            removed = tasks.pop(index - 1)
            print("Removed: {removed}\n")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Enter the valid task number.")

def main():
    tasks = load_tasks()

    while True:
        print(" --------To-Do List Manager----------")
        print("1. View Tasks")
        print("2. Add Tasks")
        print("3. Remove Tasks")
        print("4. Exit")

        choice = input("Enter your choice (1/2/3/4):").strip()

        if choice == "1":
            view_tasks(tasks)
        elif choice == "2":
            add_task(tasks)
            save_tasks(tasks)
        elif choice == "3":
            remove_tasks(tasks)
            save_tasks(tasks)
        elif choice == "4":
            save_tasks(tasks)
            print("\n GoodBye!")
            break
        else:
            print("Invalid number.")

if __name__ == "__main__":
    main()