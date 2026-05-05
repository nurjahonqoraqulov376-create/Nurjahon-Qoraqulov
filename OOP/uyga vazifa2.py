from datetime import datetime


class Task:
    def __init__(self,
                 title: str,
                 description: str | None = None,
                 priority: str | None = None,
                 status: str | None = None,
                 created_at: datetime | None = None,
                 ) -> None:

        self.title = title
        self.description = description
        self.priority = priority or 'low'
        self.status = status or 'TODO'
        self.created_at = created_at or datetime.now()

    def __str__(self):
        return f"{self.title} - {self.status} - {self.priority} - {self.created_at}"


class App:
    def __init__(self, name: str) -> None:
        self.name = name
        self.tasks: list[Task] = []
        task1 = Task("Read a book", "Read 20 pages of a Python book")
        task2 = Task("Go to the gym", "Do chest and arm workout")

        self.tasks.append(task1)
        self.tasks.append(task2)

    def task_list(self):
        if not self.tasks:
            print("Tasklar yo'q")
            return

        for index, task in enumerate(self.tasks, 1):
            print(f"{index} => {task}")

    def get_task(self):
        self.task_list()
        index = int(input("Enter task number => "))
        return self.tasks[index - 1]

    def create_task(self):
        title = input("Enter task title => ")
        description = input("Enter task description => ")
        priority = input("Enter task priority => (low,medium,high) ").lower()

        while priority not in ['low', 'medium', 'high']:
            print("invalid task priority")
            priority = input("Enter task priority => ").lower()

        new_task = Task(title, description, priority)
        self.tasks.append(new_task)

        return "Task successfully created"

    def update_task(self):
        task = self.get_task()

        print("Leave empty if you don't want to change")

        title = input("New title => ")
        description = input("New description => ")
        priority = input("New priority (low,medium,high) => ").lower()
        status = input("New status (TODO, DOING, DONE) => ").upper()

        if title:
            task.title = title

        if description:
            task.description = description

        if priority in ['low', 'medium', 'high']:
            task.priority = priority

        if status in ['TODO', 'DOING', 'DONE']:
            task.status = status

        return "Task updated successfully"

    def delete_task(self):
        self.task_list()
        index = int(input("Enter task number to delete => "))

        deleted = self.tasks.pop(index - 1)

        return f"{deleted.title} deleted successfully"

    def menu(self):
        print("""
Task List   => 1
Get task    => 2 
Add task    => 3 
Update task => 4 
Delete task => 5
Exit        => q
""")
        return input("?: ")

    def run(self):
        while True:
            choice = self.menu()

            if choice == '1':
                self.task_list()

            elif choice == '2':
                result = self.get_task()
                print(result)

            elif choice == '3':
                result = self.create_task()
                print(result)

            elif choice == '4':
                result = self.update_task()
                print(result)

            elif choice == '5':
                result = self.delete_task()
                print(result)

            elif choice == 'q':
                print("Exit...")
                break

            else:
                print("Invalid choice")


if __name__ == '__main__':
    app = App('Trello')
    app.run()