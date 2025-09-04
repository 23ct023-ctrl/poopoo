# Simple To-Do List App

def display_menu():
    print("\nTo-Do List Menu")
    print("1. View Tasks")
    print("2. Add Task")
    print("3. Exit")

def view_tasks():
    try:
        with open('todo.txt', 'r') as file:
            tasks = file.readlines()
            if tasks:
                print("\nYour To-Do List:")
                for index, task in enumerate(tasks, start=1):
                    print(f"{index}. {task.strip()}")
            else:
                print("\nNo tasks to display.")
    except FileNotFoundError:
        print("\nNo tasks saved yet.")

def add_task():
    task = input("Enter a new task: ")
    with open('todo.txt', 'a') as file:
        file.write(task + '\n')
    print("Task added!")

def main():
    while True:
        display_menu()
        choice = input("Choose an option: ")

        if choice == '1':
            view_tasks()
        elif choice == '2':
            add_task()
        elif choice == '3':
            print("Goodbye!")
            break
        else:
            print("Invalid option. Please choose a valid number.")

if __name__ == "__main__":
    main()
