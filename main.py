import csv
import math
from datetime import date, datetime
from pathlib import Path

DATA_FILE = Path(__file__).with_name("expenses.csv")
FIELDS = ["id", "date", "category", "amount", "description"]

CATEGORIES = [
    "Food",
    "Travel",
    "Shopping",
    "Bills",
    "Education",
    "Health",
    "Entertainment",
    "Other",
]


def create_file():
    """Create the CSV file with headings if it does not exist."""
    if not DATA_FILE.exists():
        with DATA_FILE.open("w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=FIELDS)
            writer.writeheader()


def load_expenses():
    """Read all saved expenses from the CSV file."""
    create_file()
    with DATA_FILE.open("r", newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def save_expenses(expenses):
    """Save the complete expense list to the CSV file."""
    with DATA_FILE.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(expenses)


def choose_category():
    print("\nChoose a category:")
    for number, category in enumerate(CATEGORIES, start=1):
        print(f"{number}. {category}")

    while True:
        choice = input("Enter category number: ").strip()
        if choice.isdigit() and 1 <= int(choice) <= len(CATEGORIES):
            return CATEGORIES[int(choice) - 1]
        print("Invalid choice. Please select a number from the list.")


def get_amount():
    while True:
        value = input("Enter amount: ₹").strip()
        try:
            amount = float(value)
            if math.isfinite(amount) and amount > 0:
                return amount
            print("Amount must be a positive number.")
        except ValueError:
            print("Please enter a valid number, such as 250 or 99.50.")


def get_expense_date():
    while True:
        value = input(
            f"Enter date (YYYY-MM-DD) or press Enter for today "
            f"[{date.today()}]: "
        ).strip()

        if not value:
            return date.today().isoformat()

        try:
            return datetime.strptime(value, "%Y-%m-%d").date().isoformat()
        except ValueError:
            print("Invalid date. Please use YYYY-MM-DD.")


def add_expense():
    expenses = load_expenses()
    next_id = max((int(item["id"]) for item in expenses), default=0) + 1

    print("\n--- Add Expense ---")
    expense_date = get_expense_date()
    category = choose_category()
    amount = get_amount()
    description = input("Enter a short description: ").strip()

    expense = {
        "id": str(next_id),
        "date": expense_date,
        "category": category,
        "amount": f"{amount:.2f}",
        "description": description or "No description",
    }

    expenses.append(expense)
    save_expenses(expenses)
    print("Expense added successfully!")


def view_expenses(expenses=None):
    if expenses is None:
        expenses = load_expenses()

    print("\n--- All Expenses ---")
    if not expenses:
        print("No expenses found.")
        return

    print(f"{'ID':<5}{'Date':<13}{'Category':<17}{'Amount':>12}  Description")
    print("-" * 72)

    for item in expenses:
        print(
            f"{item['id']:<5}{item['date']:<13}{item['category']:<17}"
            f"₹{float(item['amount']):>10.2f}  {item['description']}"
        )


def search_by_category():
    expenses = load_expenses()
    category = choose_category()
    matching = [
        item for item in expenses
        if item["category"].casefold() == category.casefold()
    ]

    print(f"\nExpenses in {category}:")
    view_expenses(matching)


def show_summary():
    expenses = load_expenses()
    if not expenses:
        print("\nNo expenses available to summarize.")
        return

    totals = {}
    overall_total = 0.0

    for item in expenses:
        amount = float(item["amount"])
        category = item["category"]
        totals[category] = totals.get(category, 0.0) + amount
        overall_total += amount

    print("\n--- Expense Summary ---")
    print(f"Total expenses: {len(expenses)}")
    print(f"Total amount spent: ₹{overall_total:.2f}")
    print("\nCategory-wise spending:")

    for category, amount in sorted(totals.items()):
        print(f"{category:<18} ₹{amount:.2f}")


def delete_expense():
    expenses = load_expenses()
    if not expenses:
        print("\nNo expenses to delete.")
        return

    view_expenses(expenses)
    expense_id = input("\nEnter the ID of the expense to delete: ").strip()

    matching = [item for item in expenses if item["id"] == expense_id]
    if not matching:
        print("Expense ID not found.")
        return

    confirm = input("Are you sure you want to delete it? (y/n): ").strip().lower()
    if confirm == "y":
        expenses = [item for item in expenses if item["id"] != expense_id]
        save_expenses(expenses)
        print("Expense deleted successfully.")
    else:
        print("Delete cancelled.")


def main():
    create_file()

    while True:
        print("\n========== PERSONAL EXPENSE TRACKER ==========")
        print("1. Add expense")
        print("2. View all expenses")
        print("3. Search expenses by category")
        print("4. View spending summary")
        print("5. Delete an expense")
        print("6. Exit")

        choice = input("Enter your choice (1-6): ").strip()

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            search_by_category()
        elif choice == "4":
            show_summary()
        elif choice == "5":
            delete_expense()
        elif choice == "6":
            print("Thank you for using Personal Expense Tracker!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 6.")


if __name__ == "__main__":
    main()
