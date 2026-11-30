def display_menu():
    print("\n====== EXPENSE TRACKER ======")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Show total spending")
    print("4. Show spending by category")
    print("5. Delete expense")
    print("6. Exit")

def add_expense(expenses):
    print("\nAdd Your Expense Details")

    while True:
        try:
            amount = float(input("Amount: "))

            if not 0 < amount < 1000000:
                print("Invalid amount. Please enter a positive number below 1,000,000.")
                continue
            break

        except ValueError:
            print("Invalid input. Please enter a valid number.")

    category = input("Category: ").strip()
    description = input("Description: ").strip()

    if not category:
        print("Invalid category. Please enter a category.")
        return

    if not description:
        print("Invalid description. Please enter a description.")
        return

    expense = {
        "amount": amount,
        "category": category,
        "description": description
    }

    expenses.append(expense)
    print("Expense added successfully!")

def view_expenses(expenses):
    if not expenses:
        print("\nNo expenses to display.")
    else:
        print("\n====== YOUR EXPENSES ======")

        for i, expense in enumerate(expenses, start=1):
            print(f"\nExpense {i}")
            print(f"Amount: {expense['amount']}")
            print(f"Category: {expense['category']}")
            print(f"Description: {expense['description']}")

def calculate_total_spending(expenses):
    total_spending = sum(expense['amount'] for expense in expenses)
    return total_spending

def calculate_spending_by_category(expenses):
    category_spending_total = {}

    for expense in expenses:
        if expense["category"] in category_spending_total:
            category_spending_total[expense["category"]] += expense["amount"]
        else:
            category_spending_total[expense["category"]] = expense["amount"]

    return category_spending_total

def delete_expense(expenses):
    if not expenses:
        print("\nNo expenses to delete.")
    else:
        print("\n====== DELETE EXPENSE ======")
        for i, expense in enumerate(expenses, start=1):
            print(f"{i}. Amount: LKR {expense['amount']}, Category: {expense['category']}, Description: {expense['description']}")

        try:
            expense_index = int(input("Enter the expense number to delete: ")) - 1
            if 0 <= expense_index < len(expenses):
                deleted_expense = expenses.pop(expense_index)
                print(f"Deleted expense: Amount: {deleted_expense['amount']}, Category: {deleted_expense['category']}, Description: {deleted_expense['description']}")
            else:
                print("Invalid expense number.")
        except ValueError:
            print("Please enter a valid number.")

def main():
    expenses = []

    while True:
        display_menu()

        x = input("Choose an option: ")

        if x == "6":
            print("Exiting Expense Tracker. Goodbye!")
            break

        elif x == "1":
            add_expense(expenses)

        elif x == "2":
            view_expenses(expenses)

        elif x == "3":
            total_spending = calculate_total_spending(expenses)
            print(f"\nTotal Spending: LKR {total_spending}")

        elif x == "4":
            category_spending_total = calculate_spending_by_category(expenses)

            print("\n====== SPENDING BY CATEGORY ======")
            for category, total in category_spending_total.items():
                print(f"{category}: LKR {total}")

        elif x == "5":
            delete_expense(expenses)

        else:
            print("Invalid option. Please try again.")


if __name__ == "__main__":
    main()
