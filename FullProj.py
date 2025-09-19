class Expense:
    def __init__(self, description, amount, category):
        self.description = description
        self.amount = amount
        self.category = category

    def __str__(self):
        return f"{self.description} - ${self.amount:.2f} ({self.category})"



class ExpenseTracker:
    def __init__(self, user_name, starting_balance):
        self.user_name = user_name
        self.balance = starting_balance
        self.expenses = []

    def add_expense(self):
        try:
            description = input("Enter expense description: ").strip()
            amount = float(input("Enter expense amount: "))
            category = input("Enter category (Food, Transport, etc.): ").strip()

            expense = Expense(description, amount, category)
            self.expenses.append(expense)
            print(f"Added: {expense}")
        except ValueError:
            print("Invalid input. Please enter a valid number for amount.")

    def view_expenses(self):
        if not self.expenses:
            print(" No expenses recorded yet.")
            return

        print("\n Expense List:")
        for index, expense in enumerate(self.expenses, start=1):
            print(f"{index}. {expense}")
        print()

    def delete_expense(self):
        self.view_expenses()
        if self.expenses:
            try:
                choice = int(input("Enter the expense number to delete: "))
                if 1 <= choice <= len(self.expenses):
                    removed = self.expenses.pop(choice - 1)
                    print(f"Removed: {removed.description}")
                else:
                    print("Invalid expense number.")
            except ValueError:
                print("Please enter a valid number.")

    def show_total_expenses(self):
        total = sum(expense.amount for expense in self.expenses)
        print(f" Total Expenses: ${total:.2f}")

    def show_balance(self):
        total_expenses = sum(expense.amount for expense in self.expenses)
        remaining = self.balance - total_expenses
        print(f" Remaining Balance: ${remaining:.2f}")

    def run(self):
        print(f"\nWelcome, {self.user_name}! Let's manage your expenses.")
        while True:
            print(f"\n===== Expense Tracker for {self.user_name} =====")
            print("1. Add Expense")
            print("2. View All Expenses")
            print("3. Show Total Expenses")
            print("4. Delete Expense")
            print("5. Show Balance")
            print("6. Exit")

            try:
                choice = int(input("Choose an option (1-6): "))
                if choice == 1:
                    self.add_expense()
                elif choice == 2:
                    self.view_expenses()
                elif choice == 3:
                    self.show_total_expenses()
                elif choice == 4:
                    self.delete_expense()
                elif choice == 5:
                    self.show_balance()
                elif choice == 6:
                    print(f"Goodbye, {self.user_name}!")
                    break
                else:
                    print("Invalid choice. Please choose between 1 and 6.")
            except ValueError:
                print("Please enter a number.")



try:
    name = input("Enter your name: ").strip()
    starting_balance = float(input("Enter your starting balance: "))
    app = ExpenseTracker(name, starting_balance)
    app.run()
except ValueError:
    print(" Please enter a valid number for starting balance.")
