import csv
import matplotlib.pyplot as plt
import datetime
import json
import os


def setup():
    while True:
        try:
            balance = float(input("Enter your current balance: "))
            break
        except ValueError:
            print("Balance must be a number")
    while True:
        try:
            income = float(input("Enter your current income: "))
            if income > 0:
                break
            else:
                print("Income must be positive")
        except ValueError:
            print("Income must be a number")
    while True:

        currency = input("Enter your currency's symbol: ").strip().upper()
        if len(currency) == 1:
            break
        else:
            print("Please enter exactly one symbol.")
    while True:
        try:
            dt = int(input("Enter pay day date: "))
            if 1 <= dt <=28:
                break
            else:
                print("Please enter a number between 1 and 28")
        except ValueError:
            print("Enter a valid day of the month.")




    data = {
        "Balance": balance,
        "Income": income,
        "Income date": dt,
        "LastAppliedIncome" : None,
        "Currency": currency,
        "Monthly": [],
        "Transactions": []
    }
    return data

def menu(data):
    date = datetime.date.today()
    print(f"""
    
    ************************
        Expense tracker
    ************************
    
    Date : {date.strftime('%B')}, {date.strftime('%Y')}
    Income : {data['Currency']}{data['Income']:.2f}
    Balance : {data['Currency']}{data['Balance']:.2f}
    
    --------------------------
    
    1. Add Transaction
    2. View all transactions
    3. Export to CSV
    4. Show charts
    5. Monthly expenses
    6. Edit monthly expenses
    7. Income
    8. Exit
    
    --------------------------
    
    """)

    while True:
        try:
            choice = int(input("Select option: "))
            if 1 <= choice <= 8:
                return choice
            else:
                print("Choose between 1 and 8.")
        except ValueError:
            print("Enter a valid number.")

def ViewTransactions(data):
    transactions = data["Transactions"]
    if not transactions:
        print("No Transacations to show.")
        return
    else:
        for i in transactions:
            print(f"""
            ___________________________
            Transaction : {i['Name']}  
            Type : {i['Type']}         
            Date : {i['Date']}         
            Amount : {i['Amount']:.2f} 
            ___________________________
            """)
def AddTransaction(data):
    transaction = data["Transactions"]
    name = input("Transaction Name: ")
    #input check
    while True:
        try:
            amount = float(input("Amount: "))
            if amount > 0:
                break
            else:
                print("Amount must be positive")
        except ValueError:
            print("Amount must be a number")
    typet = input("Type: ")
    date = datetime.date.today().strftime("%Y-%m-%d")
    new = {
        "Name": name,
        "Amount": amount,
        "Type": typet,
        "Date": date
    }
    transaction.append(new)


def BalanceCalc(data):
    transactions = data["Transactions"]
    balance = 0
    for t in transactions:
        if t["Type"].upper() == "INCOME":
            balance += t["Amount"]
        else:
            balance -= t["Amount"]

    return balance

def EditMonthly(data):
    monthly = data["Monthly"]
    while True:
        print("""\n
        ------------------------------
            0. Back to main menu
            1. Add monthly expense
            2. Delete monthly expense
        ------------------------------
        """)
        try:
            addel = int(input("\n"))
        except ValueError:
            print("Choose between 1 and 2.")
            continue

        if addel == 0:
            break

        elif addel == 1:
            name = input("Enter expense name: ")
            while True:
                try:
                    amount = float(input("Enter expense amount: "))
                    if amount > 0:
                        break
                    else:
                        print("Amount must be positive.")
                except ValueError:
                    print("Enter a number.")
            while True:
                try:
                    day = int(input("Enter the day of the month where this expense is charged: "))
                    if 1 <= day <=28:
                        break
                    else:
                        print("Day must be between 1 and 28.")
                except ValueError:
                    print("Please enter the day of the month only.")

            monthly.append(
                {"Name": name,
                 "Amount": amount,
                 "Day" : day,
                 "LastApplied" : None
                 }
            )
            print("Monthly expense added.")

        elif addel == 2:
            if not monthly:
                print("No current monthly expenses.")
                continue

            for s in monthly:
                print(f"""
                    - {s['Name']} : {s['Amount']:.2f}
                    Day of the month: {s['Day']}
                    """)

            ex = input("Enter the expense's name to delete: ")
            for t in monthly:
                if t["Name"].upper().strip() == ex.upper().strip():
                    monthly.remove(t)
                    print("Monthly expense deleted.")
                    break
            else:
                print("Monthly expense not found.")
        else:
            print("Invalid number, please try again.")


def ViewMonthly(data):
    monthly = data["Monthly"]
    if not monthly:
        print("No current monthly expenses")
    for e in monthly:
        print(f"""
            Payment '{e['Name']}'
            Amount : {e['Amount']:.2f}
            Deducted on the {e['Day']} of the month
        """)



def checkly(data):
    monthly = data["Monthly"]
    balance = data["Balance"]
    income = data["Income"]
    tdy = datetime.date.today()
    today = datetime.date.today()
    day = today.day
    month = tdy.strftime("%Y-%m")


    for c in monthly:
        if c["Day"] >= tdy.day and c.get("LastApplied") != month:
            balance -= c["Amount"]
            c["LastApplied"] = month
            print(f"{c['Name']} payment processed. {c['Amount']:.2f} deducted from balance.")


    if day >= data["Income date"] and data["LastAppliedIncome"] != month:
        balance += income
        data["LastAppliedIncome"] = month
        print(f"Income {data['Income']:.2f} added to balance.")

    return balance

def income(data):

    print(f"""
        Current income: {data["Income"]}
        Pay day: {data["Income date"]}
        
        0. Back to menu
        1. Change current income
    """)

    while True:
        try:
            choice = int(input("\n"))
            if choice in (0,1):
                break
            else:
                print("Please enter a valid number")
        except ValueError:
            print("Please enter a valid option")
    if choice == 0:
        return
    while True:

        try:
            new = float(input("Enter your new income : "))
            if new > 0.0:
                data["Income"] = new
                print("Income updated.")
                break
            else:
                print("Income must stay positive")
        except ValueError:
            print("Please enter a valid income")

    while True:
        try:
            dt = int(input("Enter payday day of the month: "))
            if 1 <= dt <=28:
                data["Income date"] = dt
                break
            else:
                print("Please enter a valid day of the month")
        except ValueError:
            print("Please enter a valid day of the month")




def save_json(data, filename="data.json"):
    with open(filename, "w") as f:
        json.dump(data, f, indent=4)

def load_json(filename="data.json"):
    with open(filename, "r") as f:
        return json.load(f)




def main():
    if os.path.exists("data.json"):
        data = load_json()
    else:
        data = setup()
        save_json(data)

    while True:
        data["Balance"] = checkly(data)
        option = menu(data)

        if option == 1:
            AddTransaction(data)
            data["Balance"] = BalanceCalc(data)
        elif option == 2:
            ViewTransactions(data)
        elif option == 3:
            print("Option currently unavailable")
            continue
        elif option == 4:
            print("Option currently unavailable")
            continue
        elif option == 5:
            ViewMonthly(data)
        elif option == 6:
            EditMonthly(data)
        elif option == 7:
            income(data)
        elif option == 8:
            save_json(data)
            break

        save_json(data)

if __name__ == "__main__":
    main()



