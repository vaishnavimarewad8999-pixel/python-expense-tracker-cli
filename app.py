import csv
import os
from datetime import datetime

DATA_FILE = "expenses.csv"

def init_file():
    if not os.path.exists(DATA_FILE):
        with open(DATA_FILE, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["date", "category", "description", "amount"])

def add_expense():
    date = input("Enter date (YYYY-MM-DD) or leave blank for today: ").strip()
    if not date:
        date = datetime.today().strftime("%Y-%m-%d")
    category = input("Enter category (e.g., food, travel, bills): ").strip()
    description = input("Enter description: ").strip()
    amount = input("Enter amount: ").strip()

    with open(DATA_FILE, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([date, category, description, amount])

    print("Expense added successfully!")

def view_expenses():
    if not os.path.exists(DATA_FILE):
        print("No expenses found.")
        return

    with open(DATA_FILE, newline="") as f:
        reader = csv.reader(f)
        next(reader, None)
        print("\nAll Expenses:")
        for row in reader:
            print(f"Date: {row[0]}, Category: {row[1]}, Description: {row[2]}, Amount: {row[3]}")

def summary_by_category():
    if not os.path.exists(DATA_FILE):
        print("No expenses found.")
        return

    totals = {}
    with open(DATA_FILE, newline="") as f:
        reader = csv.reader(f)
        next(reader, None)
        for _, category, _, amount in reader:
            try:
                amount = float(amount)
            except ValueError:
                continue
            totals[category] = totals.get(category, 0) + amount

    print("\nExpense Summary by Category:")
    for cat, total in totals.items():
        print(f"{cat}: {total}")

def main():
    init_file()
    while True:
        print("\nExpense Tracker Menu")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Summary by Category")
        print("4. Exit")

        choice = input("Choose an option (1-4): ").strip()

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            summary_by_category()
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()
