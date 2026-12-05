# Expense Tracker

# Intro
def Menu():
    print("\nWelcome to the Daily Expense Tracker!")
    print("\nMenu:")
    print("1. Add a new expense")
    print("2. View all expenses")
    print("3. Calculate total and average expense")
    print("4. Clear expenses")
    print("5. Exit")


# 1 - New Expense
def NewExpense(expenses):
    n = float(input("Enter Today's Expense: "))

    if n <= 0:
        print("Please enter a positive amount!")
        return

    print("\nSelect Expense Category:")
    print("1. Food")
    print("2. Travel")
    print("3. Other")

    category_choice = int(input("Enter category: "))

    if category_choice == 1:
        category = "Food"
    elif category_choice == 2:
        category = "Travel"
    elif category_choice == 3:
        category = "Other"
    else:
        print("Invalid category!")
        return

    expenses.append([n, category])
    print("Expense added successfully!")


# 2 - View Expenses
def ViewExpense(expenses):
    if len(expenses) == 0:
        print("No expenses added!")
    else:
        print("\nYour Expenses:")

        for expense in expenses:
            print("Amount: ₹", expense[0],
                  "| Category:", expense[1])


# 3 - Total and Average Expenses
def CalculateExpense(expenses):
    if len(expenses) == 0:
        print("No expenses added!")
    else:
        categories = ["Food", "Travel", "Other"]
        grand_total = 0

        for category in categories:
            total = 0
            count = 0

            for expense in expenses:
                if expense[1] == category:
                    total += expense[0]
                    count += 1

            if count > 0:
                average = total / count

                print("\nCategory:", category)
                print("Total expense: ₹", round(total, 2))
                print("Average expense: ₹", round(average, 2))
                print("Number of expenses:", count)
            else:
                print("\nNo expenses in", category)

            grand_total += total

        print("\nOverall Total Expense: ₹", round(grand_total, 2))


# 4 - Clear Expenses
def ClearExpense(expenses):
    if len(expenses) == 0:
        print("No expenses added!")
    else:
        print("\nClear Expenses:")
        print("1. Clear all expenses")
        print("2. Clear Food expenses")
        print("3. Clear Travel expenses")
        print("4. Clear Other expenses")

        choice = int(input("Enter your choice: "))

        if choice == 1:
            expenses.clear()
            print("All expenses cleared successfully!")

        elif choice == 2:
            expenses[:] = [expense for expense in expenses
                           if expense[1] != "Food"]
            print("Food expenses cleared successfully!")

        elif choice == 3:
            expenses[:] = [expense for expense in expenses
                           if expense[1] != "Travel"]
            print("Travel expenses cleared successfully!")

        elif choice == 4:
            expenses[:] = [expense for expense in expenses
                           if expense[1] != "Other"]
            print("Other expenses cleared successfully!")

        else:
            print("Invalid choice!")


# Main Program
expenses = []

while True:
    Menu()

    choice = int(input("\nEnter your choice: "))

    if choice == 1:
        NewExpense(expenses)

    elif choice == 2:
        ViewExpense(expenses)

    elif choice == 3:
        CalculateExpense(expenses)

    elif choice == 4:
        ClearExpense(expenses)

    elif choice == 5:
        print("Thank you for using this program!")
        break

    else:
        print("Invalid choice! Please try again.")
