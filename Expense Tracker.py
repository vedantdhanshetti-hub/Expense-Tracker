#Expense Tracker

#Intro
def Menu():
    print("Welcome to the Daily Expense Tracker!")
    print("\nMenu:")
    print("1. Add a new expense")
    print("2. View all expenses")
    print("3. Calculate total and average expense")
    print("4. Clear all expenses")
    print("5. Exit")

#1-New Expense
def NewExpense(expenses):
    n = float(input("Enter Today's Expense : "))
    expenses.append(n)
    print("Expense added successfully!")

#2-View Expenses
def ViewExpense(expenses):
    if len(expenses) == 0:
        print("No expenses added!")
    else
        print(expenses)

#3- Total And Average Expenses
def CalculateExpense(expenses):
    if len(expenses) == 0:
        print("No expenses added!")
    else:
        total = float(sum(expenses))
        average = total/len(expenses)
        print("Average expense: ", average)
        print("Total expense: ", total)

#4- Clear All Expenses
def ClearExpense(expenses):
    if len(expenses) == 0:
        print("No expenses added!")
    else:
        expenses.clear()
        print("Expenses cleared successfully!")

#5 Exit
def Exit():
    print("Thank you for using this program!")

#Main
expenses = []
choice = int(input("Enter your choice: "))
if choice == 1:
    NewExpense(expenses)
elif choice == 2:
    ViewExpense(expenses)
elif choice == 3:
    CalculateExpense(expenses)
elif choice == 4:
    ClearExpense(expenses)
elif choice == 5:
    Exit()
    break
else:
    print("Invalid choice!")
