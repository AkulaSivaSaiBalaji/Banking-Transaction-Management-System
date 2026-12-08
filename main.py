"""
main.py - Entry point for the Banking Transaction Management System.
Displays the console menu and handles user choices.
"""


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


def main():
    """Run the main application loop."""
    while True:
        display_menu()
        choice = input("\nEnter your choice: ").strip()

        if choice == "9":
            print("Thank you for using the Banking Transaction Management System. Goodbye!")
            break
        else:
            print("Feature coming soon. Please select a valid option.")


if __name__ == "__main__":
    main()
