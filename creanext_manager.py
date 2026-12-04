import json

# Mock data representing CreaNext tasks and support tickets
class MockDatabase:
    def __init__(self):
        self.tasks = [
            {"id": 1, "name": "Onboard new client", "status": "Pending", "assignee": "Alice"},
            {"id": 2, "name": "Develop feature X", "status": "In Progress", "assignee": "Bob"},
            {"id": 3, "name": "Fix bug Y", "status": "Completed", "assignee": "Alice"}
        ]
        self.support_tickets = [
            {"id": 101, "subject": "Login issue", "description": "User cannot log in", "status": "Open", "priority": "High"},
            {"id": 102, "subject": "Feature request", "description": "Add dark mode", "status": "New", "priority": "Medium"}
        ]

    def get_tasks(self):
        return self.tasks

    def update_task_status(self, task_id, new_status):
        for task in self.tasks:
            if task["id"] == task_id:
                task["status"] = new_status
                return True
        return False

    def get_support_tickets(self):
        return self.support_tickets

    def update_ticket_status(self, ticket_id, new_status):
        for ticket in self.support_tickets:
            if ticket["id"] == ticket_id:
                ticket["status"] = new_status
                return True
        return False

# Simple CLI interface to simulate mobile management
def main():
    db = MockDatabase()
    print("\n--- CreaNext Mobile Management Simulation ---\n")

    while True:
        print("\nOptions:")
        print("1. View Tasks")
        print("2. Update Task Status")
        print("3. View Support Tickets")
        print("4. Update Ticket Status")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            print("\n--- Tasks ---")
            for task in db.get_tasks():
                print(f"ID: {task['id']}, Name: {task['name']}, Status: {task['status']}, Assignee: {task['assignee']}")
        elif choice == '2':
            task_id = int(input("Enter Task ID to update: "))
            new_status = input("Enter new status (Pending, In Progress, Completed): ")
            if db.update_task_status(task_id, new_status):
                print("Task status updated successfully.")
            else:
                print("Task not found.")
        elif choice == '3':
            print("\n--- Support Tickets ---")
            for ticket in db.get_support_tickets():
                print(f"ID: {ticket['id']}, Subject: {ticket['subject']}, Status: {ticket['status']}, Priority: {ticket['priority']}")
        elif choice == '4':
            ticket_id = int(input("Enter Ticket ID to update: "))
            new_status = input("Enter new status (New, Open, Closed, Resolved): ")
            if db.update_ticket_status(ticket_id, new_status):
                print("Ticket status updated successfully.")
            else:
                print("Ticket not found.")
        elif choice == '5':
            print("Exiting.")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
