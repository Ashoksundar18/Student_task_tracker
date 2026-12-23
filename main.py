from taskmanager import TaskManager

manager = TaskManager()

while True:

    print("\n===== STUDENT TASK TRACKER =====")
    print("1. Add Task")
    print("2. List Tasks")
    print("3. Mark Complete")
    print("4. Delete Task")
    print("5. Search Task")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        manager.add_task()

    elif choice == "2":
        manager.list_tasks()

    elif choice == "3":
        manager.complete_task()

    elif choice == "4":
        manager.delete_task()

    elif choice == "5":
        manager.search_task()

    elif choice == "6":
        print("Thank you for using Student Task Tracker!")
        break

    else:
        print("Invalid choice!")