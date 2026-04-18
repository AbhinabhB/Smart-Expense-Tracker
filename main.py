import json
import os
from collections import defaultdict
from datetime import datetime

import matplotlib.pyplot as plt

FILE_NAME = "expenses.json"


# JSON Operations
def load_data():
    if not os.path.exists(FILE_NAME):
        return []
    with open(FILE_NAME, "r") as f:
        return json.load(f)


def save_data(expenses):
    with open("expenses.json", "w") as f:
        json.dump(expenses, f, indent=4)


def add_expense(expenses):
    date = input("Enter date (YYYY-MM-DD): ")
    category = input("Enter category: ")
    amount = float(input("Enter expense amount: "))
    description = input("Enter description: ")

    expense = {
        "date": date,
        "category": category,
        "amount": amount,
        "description": description
    }

    expenses.append(expense)
    save_data(expenses)
    print("Expense added!!")


def view_all_expenses(expenses):
    if not expenses:
        print("No expenses found.")
        return
    print("\n-----All Expenses-----")
    for expense in expenses:
        print(f"{expense['date']}   |   {expense['category']}   |   {expense['amount']}   |   {expense['description']}")


def monthly_summary(expenses, month):
    total = 0
    category_totals = defaultdict(float)

    for exp in expenses:
        if exp["date"].startswith(month):
            total += exp["amount"]
            category_totals[exp["category"]] += exp["amount"]

    return total, category_totals


def highest_category(category_totals):
    if not category_totals:
        return None
    return max(category_totals, key=category_totals.get)


def show_pie_chart(category_totals):
    if not category_totals:
        print("No data to display.")
        return

    labels = list(category_totals.keys())
    sizes = list(category_totals.values())

    plt.pie(sizes, labels=labels, autopct='%1.1f%%')
    plt.title("Expense Distribution")
    plt.show()


def show_insights(expenses, month):
    total, category_totals = monthly_summary(expenses, month)
    print(f"\nTotal Spending: {total}")

    if not category_totals:
        print("No expenses for this month.")
        return

    print("\nCategory Breakdown:")
    for cat, amt in category_totals.items():
        percent = (amt / total) * 100
        print(f"{cat}: {amt} ({percent:.2f})%")

    top = highest_category(category_totals)
    print(f"\nHighest Spending Category: {top}")

    choice = input("\nShow pie chart? (y/n): ")
    if choice.lower() == 'y':
        show_pie_chart(category_totals)


def main():
    expenses = load_data()

    while True:
        print("\n====== Expense Tracker ======")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Monthly Summary & Insights")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_expense(expenses)

        elif choice == "2":
            view_all_expenses(expenses)

        elif choice == "3":
            month = input("Enter month (YYYY-MM): ")
            show_insights(expenses, month)

        elif choice == "4":
            print("Exiting... Goodbye!")
            break

        else:
            print("Invalid choice! Try again.")


if __name__ == '__main__':
    main()
