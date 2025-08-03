import csv
import os

expenses = []
budget = 0.0
expenses_file = "expenses.csv"

def load_expenses():
    if os.path.exists(expenses_file):
        with open(expenses_file, mode='r', newline='') as file:
            reader = csv.DictReader(file)
            for row in reader:
                try:
                    row['amount'] = float(row['amount'])
                    expenses.append(row)
                except ValueError:
                    continue
        print("✅ Expenses loaded successfully.")
    else:
        print("📂 No previous expense file found. Starting fresh.")

def save_expenses():
    with open(expenses_file, mode='w', newline='') as file:
        fieldnames = ['date', 'category', 'amount', 'description']
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        for expense in expenses:
            writer.writerow(expense)
    print("💾 Expenses saved to file.")

def add_expense():
    date = input("Enter date (YYYY-MM-DD): ")
    category = input("Enter category (e.g., Food, Travel): ")
    try:
        amount = float(input("Enter amount spent: "))
    except ValueError:
        print("❌ Invalid amount. Please enter a number.")
        return
    description = input("Enter a brief description: ")

    expense = {
        'date': date,
        'category': category,
        'amount': amount,
        'description': description
    }
    expenses.append(expense)
    print("✅ Expense added successfully.")

def view_expenses():
    if not expenses:
        print("📭 No expenses recorded.")
        return

    print("\n📋 Expense List:")
    for i, exp in enumerate(expenses, start=1):
        if all(k in exp for k in ('date', 'category', 'amount', 'description')):
            print(f"{i}. Date: {exp['date']} | Category: {exp['category']} | Amount: ${exp['amount']:.2f} | Description: {exp['description']}")
        else:
            print(f"{i}. ⚠️ Incomplete expense entry. Skipping.")

def set_budget():
    global budget
    try:
        budget = float(input("Enter your monthly budget: "))
        print(f"✅ Budget set to ${budget:.2f}")
    except ValueError:
        print("❌ Invalid input. Please enter a numeric value.")

def track_budget():
    total_spent = sum(exp['amount'] for exp in expenses)
    if budget == 0:
        print("⚠️ No budget set. Please set your budget first.")
        return

    print(f"💰 Total spent so far: ${total_spent:.2f}")
    remaining = budget - total_spent
    if remaining < 0:
        print(f"🚨 You have exceeded your budget by ${-remaining:.2f}!")
    else:
        print(f"✅ You have ${remaining:.2f} left for the month.")

def show_menu():
    while True:
        print("\n==== Personal Expense Tracker ====")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Track Budget")
        print("4. Save Expenses")
        print("5. Exit")
        choice = input("Choose an option (1-5): ")

        if choice == '1':
            add_expense()
        elif choice == '2':
            view_expenses()
        elif choice == '3':
            set_budget()
            track_budget()
        elif choice == '4':
            save_expenses()
        elif choice == '5':
            save_expenses()
            print("👋 Goodbye!")
            break
        else:
            print("❌ Invalid option. Please try again.")

if __name__ == "__main__":
    load_expenses()
    show_menu()
