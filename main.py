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
data = {
    "income": 0,
    "savings": 0,
    "investment": 0,
    "expenses": [],
    "Remaining-balance": 0
}

print("\nWelcome to K-help me make monthly budget")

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

        elif user_choice == 6:
            print("Exiting... GoodBye! 👋")
            break
        else:
            print("Feature not implemented yet 😅")

    except Exception as e:
        print("something went wrong: ", e)

