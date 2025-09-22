tasks = []
def view_tasks():
    for i, task in enumerate(tasks,start = 1):
        print(f"{i} . {task}")
while True:
    choice = input("Choose an option between 1 and 5: ")
    if choice == '1':
        if not tasks:
            print("No tasks yet")
        else:
            view_tasks()
    elif choice == '2':
        task = input("Enter the task to do: ")
        tasks.append(task)
        print(f"Added {task} to the list.")
    elif choice == '3':
        if not tasks:
            print("No tasks to remove.")
        else:
            num_to_remove = int(input("Enter a task number to remove: "))
            if 1 <= num_to_remove <= len(tasks):
                 removed = tasks.pop(num_to_remove-1)
                 print(f"Removed - {removed}")
    elif choice == '5':
        break
    