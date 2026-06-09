class ExpenseTracker:

    def __init__(self):
        self.expenses = []

    def add_expense(self):

        expense = input("Enter expense: ")

        self.expenses.append(expense)

        print("Expense added!")

    def view_expenses(self):

        print("\nExpenses:")

        for expense in self.expenses:
            print(expense)


tracker = ExpenseTracker()


while True:

    print("\n1. Add Expense")
    print("2. View Expenses")
    print("3. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        tracker.add_expense()

    elif choice == "2":
        tracker.view_expenses()

    elif choice == "3":
        print("Goodbye!")
        break

    else:
        print("Invalid choice")