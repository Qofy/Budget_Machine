"""
App Flow (Menu System)

When the program starts, show a simple menu:

1. Enter initial income

2. Add saving

3. Add investment

4. Expense calculation

5. Show graph

6. Exit

Use a while True loop so the menu keeps showing until the user chooses "Exit".

Take input using input() and based on the choice, call the appropriate function.

2. Data Structure

You’ll need a way to keep track of money and expenses. A few options:

Use a dictionary like:

data = {
    "income": 0,
    "savings": 0,
    "investment": 0,
    "expenses": []
}


expenses can be a list of tuples or dicts:
Example: [{"item": "Shoes", "price": 50}, {"item": "Food", "price": 30}]

3. Initial Income

Ask the user to enter their total income.

Store it in data["income"].

Keep a separate variable like remaining_balance that gets updated after savings, investments, and expenses.

4. Savings and Investments

Ask the user how much they want to save/invest.

Add it to the respective key in data.

Subtract it from remaining_balance.

5. Expense Calculation

Loop until the user decides to stop adding items:

Ask for item name and price.

Append it to data["expenses"].

Subtract price from remaining_balance.

6. Saving Data

Since you know how to work with files:

Save data into a CSV file using pandas (pd.DataFrame) or just write to a text/CSV file manually.

Each row could represent an expense, with columns for item, price, and updated balance.

7. Visualization (Scatter Plot)

Load your CSV with pandas.

Use matplotlib:

x-axis: item name or index (1st expense, 2nd expense, etc.)

y-axis: expense amount.

You can also plot remaining_balance after each expense to see how it decreases.

8. Incremental Development Plan

Don’t try to code everything at once. Do it in stages:

Get the menu working.

Implement income setup.

Add savings and investment options.

Add expense recording.

Save data to file.

Read file and draw scatter plot

"""
import json
import os.path
import pandas as pd
import matplotlib.pyplot as plt

Data_files = "budget.json"

# Handling data
def load_data():
    """Load budget data from JSON file or initialize if missing"""
    if os.path.exists(Data_files):
        with open(Data_files, 'r') as f:
            return json.load(f)
    return {
        "income": 0,
        "savings": 0,
        "investment": 0,
        "expenses": [],
        "Remaining-balance": 0
    }

def save_data(data):
    """Save budget into JSON file"""
    with open(Data_files, "w") as f:
        json.dump(data, f, indent=4)

# Menu Function
def enter_income(data):
    amount = float(input("Enter your total income: "))
    data["income"] = amount
    data["Remaining-balance"] = amount
    print(f"Your initial Income is 📲: {amount}")
    save_data(data)

def add_saving(data):
    amount = float(input("How much to you want to save 💾: "))
    data["savings"] += amount
    data["Remaining-balance"] -= amount
    print(f"Your remaining balance is: {data['Remaining-balance']}")
    save_data(data)

def add_investment(data):
    amount = float(input("How much do you want to invest 🧐:  "))
    data["investment"] += amount
    data["Remaining-balance"] -= amount
    print(f"Your remaining balance is: {data["Remaining-balance"]}")
    save_data(data)

def add_expense(data):
    item = input("Enter items name ㊠: ").upper()
    price = float(input("Enter the amount: "))
    data["Remaining-balance"] -= price
    expense_entry = {"item": item, "price": price, "balance": data["Remaining-balance"]}
    data["expenses"].append(expense_entry)
    print(f"Your remaining balance is: {data['Remaining-balance']}")
    save_data(data)

def show_graph(data):
    if not data["expenses"]:
        print("No expense to show yet")
        return

    df = pd.DataFrame(data["expenses"])
    print("\n Expenses Data: ")
    print(df)

    df.reset_index().plot(kind="scatter", x="index", y="price", title="Expense Amount")
    plt.show()

    df.plot(kind="line", x="items", y="balance", marker="o", title="Balance After Each Expense")
    plt.show()

# Main Program
def main():
    data = load_data()
    print("\n Welcome to K-help me make monthly budget")

    menu = ["Enter initial income", "Add saving", "Add investment", "Expense calculation", "Show graph", "Exit"]

    while True:
        try:
            print("\n Enter your choice to start 🚀")
            for i, option in enumerate(menu, start=1):
                print(i,option)

            chioce = int(input("\n Enter a number from 1-6 to start: "))

            if chioce == 1:
                enter_income(data)
            elif chioce == 2:
                add_saving(data)
            elif chioce == 3:
                add_investment(data)
            elif chioce == 4:
                add_expense(data)
            elif chioce == 5:
                show_graph(data)
            elif chioce == 6:
                print("Exiting..... Goodbye! 👋")
                break
            else:
                print("Invalid choice. Please select 1-6")
        except Exception as e:
            print("Something went wrong: ", e)


if __name__ == "__main__":
    main()



#print("\nWelcome to K-help me make monthly budget")
"""
while True:
    try:
        display_choice = ["Enter initial income", "Add saving", "Add investment", "Expense calculation", "Show graph", "Exit"]
        print("\nEnter your choice to start 🚀")

        for index, choice in enumerate(display_choice, start=1):
            print(index, choice)

        user_choice = int(input("Enter a number from 1-6 to start: "))

        if user_choice == 1:
            user_income_amount = float(input("Enter your total income: "))
            initial_income = data["income"] = user_income_amount
            balance = data["Remaining-balance"] = user_income_amount
            print(f"Your initial Income is 📲: {initial_income}")

        elif user_choice == 2:
            user_saving_amount = float(input("How much do you want to save 💾: "))
            savings = data["savings"] = user_saving_amount
            balance -= savings
            print(f"your remaining balance is: {balance}")

        elif user_choice == 3:
            user_investment_amount = float(input("How much do you want to invest 💾: "))
            investment = data["investment"] = user_investment_amount
            balance -= investment
            print(f"your remaining balance is: {balance}")

        elif user_choice == 4:
            user_items_bought = input("Enter the item name: ").upper()
            user_expense_amount = float(input("Enter the amount: "))
            balance -= user_expense_amount
            expense_entry = {
                "item": user_items_bought,
                "price": user_expense_amount,
                "balance": balance
            }
            data["expenses"].append(expense_entry)
            print(f"your remaining balance is: {balance}")

            with open("budget.json", "w") as f:
                json.dump(data, f)

        elif user_choice == 5:
            if not data["expenses"]:
                print("No expenses to show yet.")
            else:
                df = pd.DataFrame(data["expenses"])
                print("\nExpenses Data: ")
                print(df)
                df.reset_index().plot(kind="scatter", x="index", y="price", title="Expense Amount")
                plt.show()

                df.plot(kind="line", x="item", y="balance", marker="o", title="Balance After Each Expense")

        elif user_choice == 6:
            print("Exiting... GoodBye! 👋")
            break
        else:
            print("Feature not implemented yet 😅")

    except Exception as e:
        print("something went wrong: ", e)
"""

