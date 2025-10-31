class Task:
    def __init__(self, name):
        self.name = name
        self.complete = "incomplete"

    def __str__(self):
        return f"{self.name} - {self.complete}"


class Node:
    def __init__(self, data):
        self.data = data  # The cargo of the node
        self.next = None  # Link to the next node


class LinkedList:
    def __init__(self):
        self.head = None  # Start of the chain

    def is_empty(self):
        return self.head is None

    def append(self, data):
        new_node = Node(data)
        if self.is_empty():
            self.head = new_node
            return

        current = self.head
        while current.next:
            current = current.next
        current.next = new_node

    def traverse(self):
        print("========== List Contents ===========")
        if self.is_empty():
            return []
        current = self.head
        items = []
        while current:
            items.append(current.data)
            current = current.next
        return items

    def insert_at_position(self, position, data):
        new_node = Node(data)
        if position == 0:
            new_node.next = self.head
            self.head = new_node
            return

        current = self.head
        counter = 0
        while counter < position - 1 and current.next:
            current = current.next
            counter += 1

        new_node.next = current.next
        current.next = new_node

    def get_at_position(self, position):
        current = self.head
        counter = 0
        while current and counter < position:
            current = current.next
            counter += 1
        return current.data if current else None

    def delete_at_position(self, position):
        if position == 0 and self.head:
            removed = self.head
            self.head = self.head.next
            return removed

        current = self.head
        counter = 0
        while current and counter < position - 1:
            current = current.next
            counter += 1

        if current and current.next:
            removing = current.next
            current.next = current.next.next
            return removing
        return None


class ToDoList:
    def __init__(self, list_name="My Tasks"):
        self.list_name = list_name
        self.tasks = LinkedList()

    def add_task(self, task_name):
        task = Task(task_name)
        self.tasks.append(task)
        print(f"✅ Task added: {task_name}")

    def complete_task(self, position):
        index = position - 1
        task = self.tasks.get_at_position(index)
        if task:
            task.complete = "complete"
            print(f"✅ Task {position} marked as complete.")
            return True
        print(f"❌ Invalid position: {position}")
        return False

    def remove_task(self, position):
        index = position - 1
        removed = self.tasks.delete_at_position(index)
        if removed:
            print(f"🗑️ Task {position} removed: {removed.data.name}")
            return True
        print(f"❌ Invalid position: {position}")
        return False

    def view_all_tasks(self):
        print(f"\n📋 {self.list_name}\n" + "=" * len(self.list_name))
        all_tasks = self.tasks.traverse()
        for i, task in enumerate(all_tasks, start=1):
            print(f"{i}. {task}")
    
    def view_incomplete_tasks(self):
        for i, task in enumerate(self.tasks.traverse(), start=1):
            if task.complete == "incomplete":
                print(f"{i}. {task}")

    def get_completion_stats(self):
        tasks = self.tasks.traverse()
        total = len(tasks)
        done = sum(task.complete == "complete" for task in tasks)
        print(f"✅ {done}/{total} tasks complete ({(done/total)*100:.1f}%)" if total else "No tasks yet.")


    


def test_todo_list():
    print("=== Testing To-Do List Implementation ===\n")

    todo = ToDoList("School Tasks")

    print("1. Adding tasks...")
    todo.add_task("Study for math exam")
    todo.add_task("Write history essay")
    todo.add_task("Submit science project")
    todo.add_task("Read chapter 5")

    print("\n2. Viewing all tasks:")
    todo.view_all_tasks()

    print("\n3. Completing some tasks...")
    todo.complete_task(2)
    todo.complete_task(4)

    print("\n4. Viewing tasks after completion:")
    todo.view_all_tasks()

    print("\n5. Removing a task...")
    todo.remove_task(3)
    todo.view_all_tasks()

    print("\n6. Testing edge cases...")
    print("Trying to complete task at invalid position:")
    result = todo.complete_task(10)
    print(f"Result: {result}")

    print("Trying to remove task at invalid position:")
    result = todo.remove_task(0)
    print(f"Result: {result}")

    print("\n7. Viewing incomplete tasks:")
    todo.view_incomplete_tasks()

    print("\n8. Completion stats:")
    print(todo.get_completion_stats())

    print("\n=== Test completed! ===")


test_todo_list()