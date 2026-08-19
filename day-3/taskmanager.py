import json
class TaskManager:

    def __init__(self):
        self.tasks = []
        self.load_tasks()

    def add_task(self):
        title = input("Enter the task: ")

        task = {
            "id": len(self.tasks) + 1,
            "title": title,
            "completed": False
        }

        self.tasks.append(task)

        print("Task added successfully!")

    def view_tasks(self):
        if not self.tasks:
            print("No tasks available.")
            return

        print("\nYour Tasks:")

        for task in self.tasks:

            if task["completed"]:
                status = "Done"
            else:
                status = "Pending"

            print(f'{task["id"]}. {task["title"]} - {status}')

    def mark_done(self):
        task_id = int(input("Enter task ID: "))

        for task in self.tasks:

            if task["id"] == task_id:
                task["completed"] = True
                print("Task marked as done!")
                return

        print("Task not found.")

    def remove_task(self):
        task_id = int(input("Enter task ID: "))

        for task in self.tasks:

            if task["id"] == task_id:
                self.tasks.remove(task)

                for i in range(len(self.tasks)):
                    self.tasks[i]["id"] = i + 1

                print("Task removed successfully!")
                return

        print("Task not found.")

    def save_tasks(self):
        with open("tasks.json", "w") as file:
            json.dump(self.tasks, file, indent=4)

    def load_tasks(self):
        try:
            with open("tasks.json", "r") as file:
                self.tasks = json.load(file)
            for i in range(len(self.tasks)):
                self.tasks[i]["id"] = i + 1

        except FileNotFoundError:
            self.tasks = []


manager = TaskManager()


while True:

    print("\n===== TO-DO LIST =====")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Mark Task as Done")
    print("4. Remove Task")
    print("5. Save and Exit")
    print("6. Exit Without Saving")

    choice = input("Enter your choice: ")

    if choice == "1":
        manager.add_task()

    elif choice == "2":
        manager.view_tasks()

    elif choice == "3":
        manager.mark_done()

    elif choice == "4":
        manager.remove_task()

    elif choice == "5":
        manager.save_tasks()
        print("Tasks saved. Bye!")
        break

    elif choice == "6":
        print("Changes were not saved. Bye!")
        break

    else:
        print("Invalid choice!")