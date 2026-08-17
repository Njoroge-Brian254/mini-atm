# Mini-ATM

account = {
    "name": "Monrich",
    "balance": 40000,
    "pin": "6547",
    "type": "business_account"
}

print("=== MINI-ATM ===")

pin = input("Enter your pin: ")

if pin == account["pin"]:

    while True:
        print("\n*** MENU ***")
        print("1. Check balance")
        print("2. Deposit cash")
        print("3. Withdraw cash")
        print("4. Account details")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            print("YOUR BALANCE IS:", account["balance"])

        elif choice == '2':
            amount = float(input("Enter amount: "))

            if amount <= 0:
                print("Invalid amount")
            else:
                account["balance"] = account["balance"] + amount
                print("Money deposited successfully")
                print("New balance:", account["balance"])

        elif choice == '3':
            amount = float(input("Enter amount to withdraw: "))

            if amount <= 0:
                print("Invalid amount")
            elif amount > account["balance"]:
                print("Insufficient funds")
            else:
                account["balance"] = account["balance"] - amount
                print("Money withdrawn successfully")
                print("New balance:", account["balance"])

        elif choice == '4':
            print("\n--- ACCOUNT DETAILS ---")
            print("Account Name:", account["name"])
            print("Account Balance:", account["balance"])
            print("Account Type:", account["type"])

        elif choice == '5':
            print("Thank you")
            break

        else:
            print("Invalid choice")

else:
    print("Invalid PIN")
    print("Access denied")