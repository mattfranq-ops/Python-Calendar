from datetime import datetime
import os

FILE_NAME = "tasks.txt"

# --- Helper functions ---
def load_tasks():
    """Load tasks from file if it exists."""
    tasks = []
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            for line in file:
                parts = line.strip().split(" | ")
                if len(parts) == 3:
                    description, date, completed = parts
                    tasks.append({
                        "description": description,
                        "date": date,
                        "completed": completed == "True"
                    })
    return tasks


def save_tasks(tasks):
    """Save all tasks to the file."""
    with open(FILE_NAME, "w") as file:
        for task in tasks:
            file.write(f"{task['description']} | {task['date']} | {task['completed']}\n")


def display_tasks(tasks):
    """Print all tasks in a readable format."""
    if not tasks:
        print("\nNo tasks yet! Add one to get started.\n")
        return

    print("\n--- Your To-Do List ---")
    for i, task in enumerate(tasks, start=1):
        status = "Done!" if task["completed"] else "Not done!"
        print(f"{i}. {task['description']} (Created: {task['date']}) — {status}")
    print("------------------------\n")


def add_task(tasks):
    """Add a new task with current date."""
    description = input("Enter a new task: ").strip()
    if not description:
        print("Task cannot be empty!")
        return
    date = datetime.now().strftime("%m-%d-%Y %H:%M")
    tasks.append({"description": description, "date": date, "completed": False})
    save_tasks(tasks)
    print(f"Added: '{description}' on {date}")


def complete_task(tasks):
    """Mark a task as completed."""
    display_tasks(tasks)
    try:
        index = int(input("Enter the number of the task to complete: ")) - 1
        if 0 <= index < len(tasks):
            tasks[index]["completed"] = True
            save_tasks(tasks)
            print(f"Marked '{tasks[index]['description']}' as complete.")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Please enter a valid number.")


def delete_task(tasks):
    """Delete a task by its number."""
    display_tasks(tasks)
    try:
        index = int(input("Enter the number of the task to delete: ")) - 1
        if 0 <= index < len(tasks):
            removed = tasks.pop(index)
            save_tasks(tasks)
            print(f"Deleted: '{removed['description']}'")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Please enter a valid number.")


# --- Main program ---
def main():
    print("🗒️ Welcome to your Persistent To-Do List!\n")
    tasks = load_tasks()

    while True:
        print("What would you like to do?")
        print("1: View tasks")
        print("2: Add task")
        print("3: Mark task complete")
        print("4: Delete task")
        print("5: Exit")

        choice = input("\nEnter choice (1-5): ").strip()

        if choice == "1":
            display_tasks(tasks)
        elif choice == "2":
            add_task(tasks)
        elif choice == "3":
            complete_task(tasks)
        elif choice == "4":
            delete_task(tasks)
        elif choice == "5":
            print("Goodbye! Your tasks are saved.")
            break
        else:
            print("Invalid choice. Please enter a number 1–5.\n")


if __name__ == "__main__":
    main()