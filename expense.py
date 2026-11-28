
import json
import os

FILE = "expenses.json"


# Load expenses from file
def load_expenses():
    try:
        if not os.path.exists(FILE):
            return []

        with open(FILE, "r") as f:
            data = json.load(f)

        if not isinstance(data, list):
            print("Invalid expense file format!")
            return []

        return data

    except json.JSONDecodeError:
        print("Error: Expense file contains invalid data!")
        return []

    except OSError as e:
        print("File error:", e)
        return []


# Save expenses into file
def save_expenses(expenses):
    try:
        with open(FILE, "w") as f:
            json.dump(expenses, f, indent=4)

        return True

    except OSError as e:
        print("Error saving expenses:", e)
        return False


# Add new expense
def add_expense(expenses):
    print("\n===== ADD EXPENSE =====")

    name = input("Enter expense name: ").strip()
    category = input("Enter category: ").strip()

    if not name or not category:
        print("Name and category cannot be empty!")
        return

    try:
        amount = float(input("Enter amount: "))

        if amount <= 0:
            print("Amount must be greater than zero!")
            return

        expense = {
            "name": name,
            "category": category,
            "amount": amount
        }

        expenses.append(expense)

        if save_expenses(expenses):
            print("Expense added successfully!")
        else:
            expenses.pop()
            print("Expense could not be saved!")

    except ValueError:
        print("Invalid amount! Please enter numbers only.")


# View all expenses
def view_expenses(expenses):
    print("\n===== ALL EXPENSES =====")

    if not expenses:
        print("No expenses found!")
        return

    for i, e in enumerate(expenses, start=1):
        print("\nExpense:", i)
        print("Name:", e["name"])
        print("Category:", e["category"])
        print("Amount: Rs.", e["amount"])


# Calculate total expenses
def total_expenses(expenses):
    total = sum(e["amount"] for e in expenses)

    print("\n===== TOTAL EXPENSES =====")
    print("Total Amount: Rs.", round(total, 2))


# Search expense
def search_expense(expenses):
    print("\n===== SEARCH EXPENSE =====")

    name = input("Enter expense name: ").strip().lower()

    if not name:
        print("Please enter a name!")
        return

    found = False

    for e in expenses:
        if name in e["name"].lower():
            print("\nName:", e["name"])
            print("Category:", e["category"])
            print("Amount: Rs.", e["amount"])
            found = True

    if not found:
        print("Expense not found!")


# Delete expense
def delete_expense(expenses):
    print("\n===== DELETE EXPENSE =====")

    if not expenses:
        print("No expenses available to delete!")
        return

    view_expenses(expenses)

    try:
        n = int(input("\nEnter expense number to delete: "))

        if 1 <= n <= len(expenses):
            deleted = expenses.pop(n - 1)

            if save_expenses(expenses):
                print(deleted["name"], "deleted successfully!")
            else:
                expenses.insert(n - 1, deleted)
                print("Could not save deletion!")

        else:
            print("Invalid expense number!")

    except ValueError:
        print("Please enter a valid number!")
