import json
from datetime import datetime, date

def parse_date(text):
    try:
        datetime.strptime(text, "%Y-%m-%d")
        return text            # valid, keep the string
    except ValueError:
        return None

def load_expenses():
    try:
        with open("expenses.json", "r") as f:
            data = json.load(f)
        return data
    except FileNotFoundError:
        print("no data is stored yet")
        return []

def save_expenses(expenses):
    with open("expenses.json", "w") as f:
        json.dump(expenses, f, indent=2)
        return 1

def add_expenses(data):
    date_text = parse_date(data[0])
    if date_text is None:
        print("Wrong date, use YYYY-MM-DD")
        return 0
    try:
        data[2] = float(data[2])
    except ValueError:
        print("wrong format")
        return 0
    if data[2] > 0:
        expenses = load_expenses()
        expenses.append({"date": data[0], "category": data[1], "amount": data[2], "note": data[3]})
        save_expenses(expenses)
    else:
        return 0
    return 1

def view_expenses():
    try:
        with open("expenses.json", "r") as f:
            data = json.load(f)
    except FileNotFoundError:
        print("no data saved yet!")
        return 2
    for i in range(1, len(data)+1):
        infor = data[i-1]
        print(f"{i}. {infor["date"]} | {infor["category"]} | {infor["amount"]} | {infor["note"]}")

def totals_by_category():
    totals = {}
    for item in load_expenses():
        totals[item["category"]] = totals.get(item["category"], 0) + item["amount"]
    return totals
    
def delete_expense():
    result = view_expenses()
    if result != 2:
        choose = int(input("Enter the number: "))
        data = load_expenses()
        data.pop(choose-1)
        save_expenses(data)
    return 2

def main():
    while True:
        print("1. Add expense")
        print("2. View all expenses")
        print("3. Totals by category")
        print("4. Delete an expense")
        print("5. Quit")
        print("Enter your choice: ")
        choice = input()
        try:
            choice = int(choice)
        except ValueError:
            print("Invalid choice")
        if choice == 1:
            time = input("Enter the date: ")
            if not time:
                time = str(date.today())
            category = input("Enter the category: ").strip()
            amount = input("Enter the amount: ")
            note = input("Enter the note: ").strip()
            data = [time, category, amount, note]
            add_expenses(data)
        elif choice == 2:
            view_expenses()
            continue
        elif choice == 3:
            totals = totals_by_category()
            if not totals:
                print("no expenses yet")
            else:
                for category, total in totals.items():
                    print(f"{category}: {total:.2f}")
        elif choice == 4:
            delete_expense()
        elif choice == 5:
            top = largest_expense()
            if top is None:
                print("No expenses yet")
            else:
                print(f"Largest: {top['date']} | {top['category']} | {top['amount']} | {top['note']}")
            print("Good Bye !")
            break
        else:
            print("Invalid choice")
if __name__ == "__main__":
    def largest_expense():
        expenses = load_expenses()
        if not expenses:
            return None
        return max(expenses, key=lambda e: e["amount"])
    main()