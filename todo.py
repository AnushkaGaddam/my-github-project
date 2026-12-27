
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

def main():
    while True:
        print("\n--- TO-DO LIST ---")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Exit")
        print("5. Complete Task")

        choice = input("Enter choice: ")

        if choice == "1":
            add_task()
        elif choice == "2":
            view_tasks()
        elif choice == "5":
           complete_task()
        elif choice == "3":
            break
        else:
            print("Invalid choice")
def complete_task():
    view_tasks()
    if tasks:
        try:
            index = int(input("Enter completed task number: "))
            if 1 <= index <= len(tasks):
                print("Task completed:", tasks[index - 1])
            else:
                print("Invalid task number")
        except ValueError:
            print("Enter a valid number")

if __name__ == "__main__":
    main()
