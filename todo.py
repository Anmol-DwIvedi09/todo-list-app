tasks = []


def add_task():
    task = input("Enter task: ")
    tasks.append(task)
    print("Task added successfully.")


def view_tasks():
    if len(tasks) == 0:
        print("No tasks available.")
    else:
        print("\nYour Tasks:")
        for i, task in enumerate(tasks, start=1):
            print(f"{i}. {task}")


def remove_task():
    view_tasks()

    if len(tasks) == 0:
        return

    task_num = int(input("Enter task number to remove: "))

    if 1 <= task_num <= len(tasks):
        removed = tasks.pop(task_num - 1)
        print(f"{removed} removed successfully.")
    else:
        print("Invalid task number.")


def save_tasks():
    with open("tasks.txt", "w") as file:
        for task in tasks:
            file.write(task + "\n")

    print("Tasks saved successfully.")


def load_tasks():
    try:
        with open("tasks.txt", "r") as file:
            for line in file:
                tasks.append(line.strip())

    except FileNotFoundError:
        pass


def main():
    load_tasks()

    while True:
        print("\n===== TO-DO LIST =====")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Remove Task")
        print("4. Save Tasks")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_task()

        elif choice == "2":
            view_tasks()

        elif choice == "3":
            remove_task()

        elif choice == "4":
            save_tasks()

        elif choice == "5":
            save_tasks()
            print("Goodbye!")
            break

        else:
            print("Invalid Choice")


if __name__ == "__main__":
    main()
