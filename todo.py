
tasks = []

def add_task():
    task = input("Enter task: ")
    tasks.append(task)
    print("Task added successfully!")

def view_tasks():
    if not tasks:
        print("No tasks available.")
    else:
        for i, task in enumerate(tasks, 1):
            print(i, task)

def delete_task():
    view_tasks()
    if tasks:
        try:
            index = int(input("Enter task number to delete: "))
            if 1 <= index <= len(tasks):
                removed = tasks.pop(index - 1)
                print("Deleted:", removed)
            else:
                print("Invalid task number")
        except ValueError:
            print("Enter a valid number")

def main():
    while True:
        print("\n--- TO-DO LIST ---")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Exit")
        print("4. Delete Task")

        choice = input("Enter choice: ")

        if choice == "1":
            add_task()
        elif choice == "2":
            view_tasks()
        elif choice == "3":
            break
        elif choice == "4":
            delete_task()
        else:
            print("Invalid choice")

if __name__ == "__main__":
    main()
