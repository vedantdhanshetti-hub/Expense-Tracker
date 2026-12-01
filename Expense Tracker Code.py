# Expense Tracker

def Menu():
    print("\nWelcome to the Daily Expense Tracker!")
    print("\nMenu:")
    print("1. Add a new expense")
    print("2. View all expenses")
    print("3. Calculate total and average expense")
    print("4. Clear all expenses")
    print("5. Exit")


# 1 - New Expense
def NewExpense(expenses):
    n = float(input("Enter Today's Expense: "))

    if n > 0:
        expenses.append(n)
        print("Expense added successfully!")
    else:
        print("Please enter a positive amount!")


# 2 - View Expenses
def ViewExpense(expenses):
    if len(expenses) == 0:
        print("No expenses added!")
    else:
        print("Your expenses are:", expenses)


# 3 - Total and Average Expenses
def CalculateExpense(expenses):
    if len(expenses) == 0:
        print("No expenses added!")
    else:
        total = sum(expenses)
        average = total / len(expenses)

        print("Total expense:", total)
        print("Average expense:", average)


# 4 - Clear All Expenses
def ClearExpense(expenses):
    if len(expenses) == 0:
        print("No expenses added!")
    else:
        expenses.clear()
        print("Expenses cleared successfully!")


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