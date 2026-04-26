import json
from datetime import datetime

class ExpenseTracker:
    def __init__(self, filename="expenses.json"):
        self.filename = filename
        self.expenses = self.load_expenses()

    def load_expenses(self):
        try:
            with open(self.filename, "r") as file:
                return json.load(file)
        except FileNotFoundError:
            return []

    def save_expenses(self):
        with open(self.filename, "w") as file:
            json.dump(self.expenses, file, indent=4)

    def add_expense(self, amount, category):
        expense = {
            "amount": amount,
            "category": category,
            "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        self.expenses.append(expense)
        self.save_expenses()
        print("Expense added successfully!")

    def view_expenses(self):
        if not self.expenses:
            print("No expenses found.")
            return
        for exp in self.expenses:
            print(exp)

    def total_expense(self):
        total = sum(exp["amount"] for exp in self.expenses)
        print(f"Total Expense: ₹{total}")


def main():
    tracker = ExpenseTracker()

    while True:
        print("\n1. Add Expense\n2. View Expenses\n3. Total Expense\n4. Exit")
        choice = input("Enter choice: ")

        if choice == "1":
            amount = float(input("Enter amount: "))
            category = input("Enter category: ")
            tracker.add_expense(amount, category)

        elif choice == "2":
            tracker.view_expenses()

        elif choice == "3":
            tracker.total_expense()

        elif choice == "4":
            break

        else:
            print("Invalid choice!")

if __name__ == "__main__":
    main()