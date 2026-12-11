tasks = []
def show_tasks():
    if len(tasks) == 0:
        print("\nYour To-Do List is empty!")
    else:
        print("\n----- YOUR TO-DO LIST -----")
        for i, task in enumerate(tasks, start=1):
            print(f"{i}. {task}")
def add_task():
    task = input("\nEnter a new task: ")
    tasks.append(task)
    print("Task added successfully!")
def update_task():
    show_tasks()
    if len(tasks) == 0:
        return
    try:
        task_number = int(input("\nEnter task number to update: "))
        if 1 <= task_number <= len(tasks):
            new_task = input("Enter the updated task: ")
            tasks[task_number - 1] = new_task
            print("Task updated successfully!")
        else:
            print("Invalid task number!")
    except ValueError:
        print("Please enter a valid number!")
def delete_task():
    show_tasks()
    if len(tasks) == 0:
        return
    try:
        task_number = int(input("\nEnter task number to delete: "))
        if 1 <= task_number <= len(tasks):
            removed_task = tasks.pop(task_number - 1)
            print(f"'{removed_task}' deleted successfully!")
        else:
            print("Invalid task number!")
    except ValueError:
        print("Please enter a valid number!")
while True:
    print("\n========== TO-DO LIST ==========")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Exit")
    choice = input("\nEnter your choice (1-5): ")
    if choice == "1":
        add_task()
    elif choice == "2":
        show_tasks()
    elif choice == "3":
        update_task()
    elif choice == "4":
        delete_task()
    elif choice == "5":
        print("\nThank you for using To-Do List!")
        break
    else:
        print("Invalid choice! Please try again.")