"""
main.py - Entry point for the Banking Transaction Management System.
Displays the console menu and handles user choices.
"""

from bank import Bank


def display_menu():
    """Display the main menu options to the user."""
    print("\n========================================")
    print("BANKING TRANSACTION MANAGEMENT SYSTEM")
    print("========================================")
    print("1. Customer Registration")
    print("2. Create Account")
    print("3. Deposit Money")
    print("4. Withdraw Money")
    print("5. Fund Transfer")
    print("6. Balance Enquiry")
    print("7. Transaction History")
    print("8. Close Account")
    print("9. Exit")


def handle_customer_registration(bank):
    """Collect customer details from the user and register the customer."""
    print("\n--- Customer Registration ---")
    name = input("Enter customer name: ")
    age_input = input("Enter customer age: ")
    phone = input("Enter 10-digit phone number: ")

    try:
        age = int(age_input)
        customer = bank.register_customer(name, age, phone)
        print("\nCustomer registered successfully!")
        customer.display_details()
    except ValueError as error:
        print(f"\nRegistration failed: {error}")


def handle_create_account(bank):
    """Collect customer ID and initial deposit to create a savings account."""
    print("\n--- Create Savings Account ---")
    customer_id = input("Enter Customer ID (e.g., CUST1001): ")
    deposit_input = input("Enter initial deposit amount (minimum ₹500): ")

    try:
        initial_deposit = float(deposit_input)
        account = bank.create_account(customer_id, initial_deposit)
        print("\nSavings account created successfully!")
        print(f"Account Number : {account.account_number}")
        print(f"Customer ID    : {account.customer_id}")
        print(f"Account Type   : {account.account_type}")
        print(f"Balance        : ₹{account.get_balance():.2f}")
        print(f"Status         : {account.status}")
    except ValueError as error:
        print(f"\nAccount creation failed: {error}")


def handle_deposit(bank):
    """Collect account number and deposit amount to add funds."""
    print("\n--- Deposit Money ---")
    account_number = input("Enter Account Number (e.g., ACC1001): ")
    amount_input = input("Enter deposit amount: ")

    try:
        amount = float(amount_input)
        new_balance = bank.deposit_money(account_number, amount)
        print(f"\nDeposit successful! Updated Balance: ₹{new_balance:.2f}")
    except ValueError as error:
        print(f"\nDeposit failed: {error}")


def handle_withdraw(bank):
    """Collect account number and withdrawal amount to withdraw funds."""
    print("\n--- Withdraw Money ---")
    account_number = input("Enter Account Number (e.g., ACC1001): ")
    amount_input = input("Enter withdrawal amount: ")

    try:
        amount = float(amount_input)
        new_balance = bank.withdraw_money(account_number, amount)
        print(f"\nWithdrawal successful! Updated Balance: ₹{new_balance:.2f}")
    except ValueError as error:
        print(f"\nWithdrawal failed: {error}")


def handle_transfer(bank):
    """Collect sender, receiver, and amount to perform a fund transfer."""
    print("\n--- Fund Transfer ---")
    sender_acc = input("Enter Sender Account Number: ")
    receiver_acc = input("Enter Receiver Account Number: ")
    amount_input = input("Enter transfer amount: ")

    try:
        amount = float(amount_input)
        sender_bal, _ = bank.transfer_funds(sender_acc, receiver_acc, amount)
        print("\nFund transfer successful!")
        print(f"Amount Transferred     : ₹{amount:.2f}")
        print(f"Sender Updated Balance : ₹{sender_bal:.2f}")
    except ValueError as error:
        print(f"\nFund transfer failed: {error}")


def handle_balance_enquiry(bank):
    """Display account details and current balance."""
    print("\n--- Balance Enquiry ---")
    account_number = input("Enter Account Number (e.g., ACC1001): ")

    try:
        details = bank.balance_enquiry(account_number)
        print("\nAccount Details:")
        print(f"Customer Name  : {details['customer_name']}")
        print(f"Account Number : {details['account_number']}")
        print(f"Account Type   : {details['account_type']}")
        print(f"Current Balance: ₹{details['balance']:.2f}")
        print(f"Account Status : {details['status']}")
    except ValueError as error:
        print(f"\nBalance enquiry failed: {error}")


def handle_transaction_history(bank):
    """Display all recorded transactions for an account."""
    print("\n--- Transaction History ---")
    account_number = input("Enter Account Number (e.g., ACC1001): ")

    try:
        history = bank.get_transaction_history(account_number)
        if not history:
            print("\nNo transactions found for this account.")
            return

        print(f"\nTransaction History for {account_number.strip().upper()}:")
        print("-" * 78)
        print(f"{'Date':<12} {'Time':<10} {'Type':<14} {'Amount':>12}  {'Description'}")
        print("-" * 78)
        for txn in history:
            print(
                f"{txn['date']:<12} {txn['time']:<10} {txn['type']:<14} "
                f"₹{txn['amount']:>10.2f}  {txn['description']}"
            )
        print("-" * 78)
    except ValueError as error:
        print(f"\nCould not retrieve transaction history: {error}")


def main():
    """Run the main application loop."""
    bank = Bank()

    while True:
        display_menu()
        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            handle_customer_registration(bank)
        elif choice == "2":
            handle_create_account(bank)
        elif choice == "3":
            handle_deposit(bank)
        elif choice == "4":
            handle_withdraw(bank)
        elif choice == "5":
            handle_transfer(bank)
        elif choice == "6":
            handle_balance_enquiry(bank)
        elif choice == "7":
            handle_transaction_history(bank)
        elif choice == "9":
            print("Thank you for using the Banking Transaction Management System. Goodbye!")
            break
        else:
            print("Invalid choice or feature not yet implemented.")


if __name__ == "__main__":
    main()
