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


def main():
    """Run the main application loop."""
    bank = Bank()

    while True:
        display_menu()
        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            handle_customer_registration(bank)
        elif choice == "9":
            print("Thank you for using the Banking Transaction Management System. Goodbye!")
            break
        else:
            print("Invalid choice or feature not yet implemented.")


if __name__ == "__main__":
    main()
