
# Personal Expense Tracker

# Ask the user to enter an expense.
def add_expense(expenses):
    item = input("Enter item: ")
    category = input("Enter category: ")
    try:
        amount = float(input("Enter amount: "))
    except ValueError:
        print("Please enter a number.")
        return expenses

    if amount < 0:
        print("Amount cannot be negative.")
    else:
        expense = {"item": item, "category": category, "amount": amount}
        expenses.append(expense)
        print("Expense added!")
    return expenses


# Display all saved expenses.
def view_expenses(expenses):
    for expense in expenses:
        print(expense)
    return len(expenses)


# Calculate the total and average.
def calculate_total(expenses):
    total = 0
    for expense in expenses:
        total = total + expense["amount"]
    if len(expenses) > 0:
        average = total / len(expenses)
    else:
        average = 0
    return total, average


# Show categories without repeating them.
def show_categories(expenses):
    categories = set()
    for expense in expenses:
        categories.add(expense["category"])
    print(categories)
    return categories


# Save expenses to a text file.
def save_expenses(expenses):
    with open("expenses.txt", "w") as file:
        for expense in expenses:
            file.write(expense["item"] + "," + expense["category"] + "," + str(expense["amount"]) + "\n")
    return len(expenses)


# Load saved expenses from a text file.
def load_expenses(expenses):
    try:
        with open("expenses.txt", "r") as file:
            for line in file:
                parts = line.strip().split(",")
                expense = {"item": parts[0], "category": parts[1], "amount": float(parts[2])}
                expenses.append(expense)
    except FileNotFoundError:
        pass
    return expenses


# Run the main menu.
def main():
    expenses = []
    expenses = load_expenses(expenses)

    menu = ("1. Add an expense", "2. View all expenses",
            "3. Show total and average", "4. Show unique categories",
            "5. Save and exit")

    while True:
        print("\nPERSONAL EXPENSE TRACKER")
        for option in menu:
            print(option)

        choice = input("Choose an option: ")

        if choice == "1":
            expenses = add_expense(expenses)
        elif choice == "2":
            view_expenses(expenses)
        elif choice == "3":
            total, average = calculate_total(expenses)
            print("Total: $", round(total, 2))
            print("Average: $", round(average, 2))
        elif choice == "4":
            show_categories(expenses)
        elif choice == "5":
            save_expenses(expenses)
            print("Expenses saved. Goodbye!")
            break
        else:
            print("Invalid choice.")


main()
