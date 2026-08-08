import json
import os
from datetime import datetime

FILE = "finance_data.json"


# -----------------------------
# Load and Save Data
# -----------------------------
def load_data():
    if os.path.exists(FILE):
        with open(FILE, "r") as f:
            return json.load(f)
    return []


def save_data(data):
    with open(FILE, "w") as f:
        json.dump(data, f, indent=4)


# -----------------------------
# Add Transaction
# -----------------------------
def add_transaction(data):
    print("\n--- Add Transaction ---")

    transaction_type = input("Enter type (income/expense): ").lower()

    if transaction_type not in ["income", "expense"]:
        print("Invalid type!")
        return

    try:
        amount = float(input("Enter amount: ₹"))
    except ValueError:
        print("Please enter a valid amount.")
        return

    category = input("Enter category: ")

    description = input("Enter description: ")

    transaction = {
        "type": transaction_type,
        "amount": amount,
        "category": category,
        "description": description,
        "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }

    data.append(transaction)
    save_data(data)

    print("Transaction added successfully!")


# -----------------------------
# View Transactions
# -----------------------------
def view_transactions(data):
    print("\n--- Transaction History ---")

    if not data:
        print("No transactions found.")
        return

    for i, transaction in enumerate(data, 1):
        print(f"\n{i}. {transaction['date']}")
        print(f"   Type        : {transaction['type']}")
        print(f"   Amount      : ₹{transaction['amount']:.2f}")
        print(f"   Category    : {transaction['category']}")
        print(f"   Description : {transaction['description']}")


# -----------------------------
# Financial Summary
# -----------------------------
def financial_summary(data):
    income = sum(
        t["amount"] for t in data
        if t["type"] == "income"
    )

    expenses = sum(
        t["amount"] for t in data
        if t["type"] == "expense"
    )

    balance = income - expenses

    print("\n--- Financial Summary ---")
    print(f"Total Income   : ₹{income:.2f}")
    print(f"Total Expenses : ₹{expenses:.2f}")
    print(f"Balance        : ₹{balance:.2f}")

    if income > 0:
        savings_rate = (balance / income) * 100
        print(f"Savings Rate   : {savings_rate:.2f}%")

    if balance < 0:
        print("⚠ Warning: Your expenses are greater than your income.")
    elif balance == 0:
        print("Your income and expenses are equal.")
    else:
        print("Good! You are maintaining a positive balance.")


# -----------------------------
# Category-wise Expenses
# -----------------------------
def category_analysis(data):
    expenses = {}

    for transaction in data:
        if transaction["type"] == "expense":
            category = transaction["category"]

            if category not in expenses:
                expenses[category] = 0

            expenses[category] += transaction["amount"]

    print("\n--- Category-wise Expenses ---")

    if not expenses:
        print("No expenses found.")
        return

    for category, amount in expenses.items():
        print(f"{category:<20} ₹{amount:.2f}")


# -----------------------------
# Financial Advice
# -----------------------------
def financial_advice(data):
    income = sum(
        t["amount"] for t in data
        if t["type"] == "income"
    )

    expenses = sum(
        t["amount"] for t in data
        if t["type"] == "expense"
    )

    if income == 0:
        print("\nAdd some income information first.")
        return

    savings = income - expenses
    savings_rate = (savings / income) * 100

    print("\n--- Personal Finance Advice ---")

    if savings_rate < 0:
        print("⚠ You are spending more than you earn.")
        print("Try reducing unnecessary expenses.")

    elif savings_rate < 10:
        print("Your savings rate is low.")
        print("Try saving at least 10% of your income.")

    elif savings_rate < 20:
        print("Good start!")
        print("Try increasing your savings toward 20%.")

    else:
        print("Excellent!")
        print("You are maintaining a healthy savings rate.")

    # Find highest expense category
    categories = {}

    for t in data:
        if t["type"] == "expense":
            category = t["category"]
            categories[category] = categories.get(
                category, 0
            ) + t["amount"]

    if categories:
        highest = max(categories, key=categories.get)

        print(
            f"Your highest spending category is "
            f"'{highest}' with ₹{categories[highest]:.2f}."
        )


# -----------------------------
# Main Menu
# -----------------------------
def main():
    data = load_data()

    while True:

        print("\n==============================")
        print("   PERSONAL FINANCE ASSISTANT")
        print("==============================")
        print("1. Add Income / Expense")
        print("2. View Transactions")
        print("3. Financial Summary")
        print("4. Category-wise Expenses")
        print("5. Financial Advice")
        print("6. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            add_transaction(data)

        elif choice == "2":
            view_transactions(data)

        elif choice == "3":
            financial_summary(data)

        elif choice == "4":
            category_analysis(data)

        elif choice == "5":
            financial_advice(data)

        elif choice == "6":
            print("\nThank you for using Personal Finance Assistant!")
            break

        else:
            print("Invalid choice. Please try again.")


# Start program
if __name__ == "__main__":
    main()