import json
print("==============================")
print("PERSONAL FINANCE TRACKER")
print("==============================")
print("Welcome to your finance tracker")

DATA_FILE = "finance_data.json"

try:
    with open(DATA_FILE, "r", encoding="utf-8") as file:
        data = json.load(file)

    name = data["name"]
    income = data["income"]
    total_income = income
    total_expenses = data["total_expenses"]
    expenses = data["expenses"]
    transactions = data["transactions"]

    print("Welcome back", name)

except FileNotFoundError:
    name = input("Enter your name: ")
    print("Welcome", name)

    print("----- ADD INCOME -----")
    income = float(input("Enter your income: "))

    total_income = income
    total_expenses = 0
    expenses = []
    transactions = []


def calculate_balance(user_income, user_total_expenses):
    """Calculate the remaining balance."""
    calculated_balance = user_income - user_total_expenses
    return calculated_balance


def save_data():
    data = {
        "name": name,
        "income": income,
        "total_expenses": total_expenses,
        "expenses": expenses,
        "transactions": transactions
    }

    try:
        with open(DATA_FILE, "w", encoding="utf-8") as file:
            json.dump(data, file, ensure_ascii=False, indent=4)

        print("Data saved successfully!")

    except OSError as error:
        print("Error saving data:", error)


while True:
    print("\n===== MAIN MENU ====")
    print("1. Add Expense")
    print("2. View Transactions")
    print("3. View Balance")
    print("4. Exit")
    choice = input("choose an option")
    if choice == "1":
        print("Add Expense Selected")

        while True:
            try:
                expense = float(input("Enter your expense (0 to finish): "))
            except ValueError:
                print("Invalid input! Please enter a number.")
                continue

            if expense == 0:
                break

            if expense < 0:
                print("Invalid expense! Please enter a positive number.")
                continue

            category = input("Enter expense category: ")

            total_expenses += expense
            expenses.append(expense)

            transaction = {
                "amount": expense,
                "category": category
            }

            transactions.append(transaction)
            save_data()

            print("Expense added successfully!")
            print("Total expenses:", total_expenses)

    elif choice == "2":
        print("View Transactions Selected")

        if not transactions:
            print("No expenses recorded")
        else:
            print("Your expense history:")

            for transaction in transactions:
                print("Amount:", transaction["amount"])
                print("Category:", transaction["category"])
                print("--------------------")

            print("Number of expenses:", len(expenses))

            if expenses:
                average_expense = sum(expenses) / len(expenses)
                print("Average expense:", average_expense)
            else:
                print("No expenses to calculate average.")
    elif choice == "3":
        print("View Balance Selected")

        final_balance = calculate_balance(income, total_expenses)

        print("Your total income:", income)
        print("Your total expenses:", total_expenses)
        print("Your remaining balance:", final_balance)
    elif choice == "4":
        save_data()
        print("Goodbye! Your data has been saved.")
        break
    else:
        print("Invalid choice! Try again.")
