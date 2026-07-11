def menu():
    print("1. add expenses")
    print("2. view expenses")
    print("3. total spending")
    print("4. category summary")
    print("5. delete expense")
    print("6. exit ")

while True:
    menu()
    choice = input("Enter your choice: ")

    if choice == "1":
        print("Add Expense selected")

    elif choice == "2":
        print("View Expenses selected")

    elif choice == "3":
        print("Total Spending selected")

    elif choice == "4":
        print("Category Summary selected")

    elif choice == "5":
        print("Delete Expense selected")

    elif choice == "6":
        print("Thank you for using Expense Tracker!")
        break

    else:
        print("Invalid choice. Please try again.")
