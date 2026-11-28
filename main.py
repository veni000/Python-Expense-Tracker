
from expense import (
    load_expenses,
    add_expense,
    view_expenses,
    total_expenses,
    search_expense,
    delete_expense
)


# Display menu
def show_menu():
    print("\n================================")
    print("       EXPENSE TRACKER")
    print("================================")
    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. Calculate Total Expenses")
    print("4. Search Expense")
    print("5. Delete Expense")
    print("6. Exit")
    print("================================")


# Main function
def main():

    expenses = load_expenses()

    while True:

        show_menu()

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_expense(expenses)

        elif choice == "2":
            view_expenses(expenses)

        elif choice == "3":
            total_expenses(expenses)

        elif choice == "4":
            search_expense(expenses)

        elif choice == "5":
            delete_expense(expenses)

        elif choice == "6":
            print("\nThank you for using Expense Tracker!")
            print("Your expenses are saved successfully.")
            break

        else:
            print("Invalid choice! Please select 1 to 6.")


# Program execution
if __name__ == "__main__":
    main()
