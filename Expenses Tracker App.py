# Expense Tracker System

FILE_NAME = "expenses.txt"

# ---------------- ADD EXPENSE ----------------
def add_expense():
    try:
        date = input("Enter date (YYYY-MM-DD): ")
        category = input("Enter category (Food, Travel, Shopping, etc.): ")
        amount = float(input("Enter amount: "))

        with open(FILE_NAME, "a") as file:
            file.write(f"{date},{category},{amount}\n")

        print(" Expense added successfully!\n")

    except ValueError:
        print(" Invalid amount! Please enter a number.\n")


# ---------------- VIEW EXPENSES ----------------
def view_expenses():
    try:
        with open(FILE_NAME, "r") as file:
            data = file.readlines()

            if not data:
                print("No expenses found.\n")
                return

            print("\n--- All Expenses ---")
            for line in data:
                date, category, amount = line.strip().split(",")
                print(f"Date: {date} | Category: {category} | Amount: {amount}")
            print()

    except FileNotFoundError:
        print("No expense file found yet.\n")


# ---------------- TOTAL EXPENSE ----------------
def total_expense():
    total = 0
    try:
        with open(FILE_NAME, "r") as file:
            for line in file:
                _, _, amount = line.strip().split(",")
                total += float(amount)

        print(f"\n Total Expense: {total}\n")

    except FileNotFoundError:
        print("No expense file found.\n")
    except Exception as e:
        print("Error:", e)


# ---------------- SEARCH BY CATEGORY ----------------
def search_category():
    category_input = input("Enter category to search: ").lower()

    found = False

    try:
        with open(FILE_NAME, "r") as file:
            print(f"\n--- Expenses for '{category_input}' ---")
            for line in file:
                date, category, amount = line.strip().split(",")

                if category.lower() == category_input:
                    print(f"Date: {date} | Category: {category} | Amount: {amount}")
                    found = True

        if not found:
            print("No matching records found.\n")
        else:
            print()

    except FileNotFoundError:
        print("No expense file found.\n")


# ---------------- MAIN MENU ----------------
def main():
    while True:
        print("====== Personal Expense Tracker ======")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Total Expense")
        print("4. Search by Category")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            add_expense()
        elif choice == '2':
            view_expenses()
        elif choice == '3':
            total_expense()
        elif choice == '4':
            search_category()
        elif choice == '5':
            print("Exiting program... ")
            break
        else:
            print(" Invalid choice! Try again.\n")


# Run program
if __name__ == "__main__":
    main()