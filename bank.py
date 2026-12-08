"""
bank.py - Contains the Bank class that manages customers, accounts, and transactions.
"""

import math
from datetime import datetime
from customer import Customer
from savings_account import SavingsAccount
import storage


class Bank:
    """Manages banking records and operations."""

    def __init__(
        self,
        customers_file=storage.DEFAULT_CUSTOMERS_FILE,
        accounts_file=storage.DEFAULT_ACCOUNTS_FILE,
        transactions_file=storage.DEFAULT_TRANSACTIONS_FILE,
    ):
        """Load existing customers, accounts, and transactions from TXT files."""
        self.customers_file = customers_file
        self.accounts_file = accounts_file
        self.transactions_file = transactions_file

        self.customers = storage.load_customers(self.customers_file)
        self.accounts = storage.load_accounts(self.accounts_file)
        self.transactions = storage.load_transactions(self.transactions_file)

    def generate_customer_id(self):
        """Generate a unique customer ID such as CUST1001."""
        next_number = 1001
        for existing_id in self.customers:
            if existing_id.startswith("CUST"):
                try:
                    number_part = int(existing_id[4:])
                    if number_part >= next_number:
                        next_number = number_part + 1
                except ValueError:
                    continue
        return f"CUST{next_number}"

    def generate_account_number(self):
        """Generate a unique account number such as ACC1001."""
        next_number = 1001
        for existing_acc in self.accounts:
            if existing_acc.startswith("ACC"):
                try:
                    number_part = int(existing_acc[3:])
                    if number_part >= next_number:
                        next_number = number_part + 1
                except ValueError:
                    continue
        return f"ACC{next_number}"

    def register_customer(self, name, age, phone):
        """Validate customer details, create a Customer object, and store it."""
        clean_name = name.strip()
        if not clean_name:
            raise ValueError("Customer name cannot be empty.")
        if "|" in clean_name:
            raise ValueError("Customer name cannot contain '|'.")
        if not clean_name.replace(" ", "").isalpha():
            raise ValueError("Customer name must contain only letters and spaces.")

        if age < 18 or age > 120:
            raise ValueError("Customer age must be between 18 and 120.")

        clean_phone = phone.strip()
        if not clean_phone.isdigit() or len(clean_phone) != 10:
            raise ValueError("Phone number must be exactly 10 digits.")

        customer_id = self.generate_customer_id()
        while customer_id in self.customers:
            customer_id = self.generate_customer_id()

        new_customer = Customer(customer_id, clean_name, age, clean_phone)
        self.customers[customer_id] = new_customer
        storage.save_customers(self.customers, self.customers_file)
        return new_customer

    def create_account(self, customer_id, initial_deposit):
        """Create a new SavingsAccount for an existing customer."""
        clean_customer_id = customer_id.strip().upper()
        if not clean_customer_id or clean_customer_id not in self.customers:
            raise ValueError("Customer ID does not exist. Please register the customer first.")

        if not math.isfinite(initial_deposit) or initial_deposit < SavingsAccount.MINIMUM_BALANCE:
            raise ValueError(
                f"Initial deposit must be at least ₹{SavingsAccount.MINIMUM_BALANCE:.2f}."
            )

        account_number = self.generate_account_number()
        while account_number in self.accounts:
            account_number = self.generate_account_number()

        new_account = SavingsAccount(account_number, clean_customer_id, round(float(initial_deposit), 2))
        self.accounts[account_number] = new_account
        self.transactions[account_number] = []
        self.record_transaction(
            account_number,
            "Deposit",
            initial_deposit,
            "Initial deposit on account opening",
        )
        storage.save_accounts(self.accounts, self.accounts_file)
        storage.save_transactions(self.transactions, self.transactions_file)
        return new_account

    def record_transaction(self, account_number, txn_type, amount, description):
        """Record a transaction with current date and time for an account."""
        now = datetime.now()
        entry = {
            "date": now.strftime("%Y-%m-%d"),
            "time": now.strftime("%H:%M:%S"),
            "type": txn_type,
            "amount": round(float(amount), 2),
            "description": description,
        }
        if account_number not in self.transactions:
            self.transactions[account_number] = []
        self.transactions[account_number].append(entry)

    def get_account(self, account_number):
        """Find and return an account by account number, or raise an error."""
        clean_acc = account_number.strip().upper()
        if clean_acc not in self.accounts:
            raise ValueError("Account not found. Please check the account number.")
        return self.accounts[clean_acc]

    def balance_enquiry(self, account_number):
        """Return account and customer summary details for balance enquiry."""
        account = self.get_account(account_number)
        customer = self.customers.get(account.customer_id)
        customer_name = customer.name if customer else "Unknown"

        return {
            "customer_name": customer_name,
            "account_number": account.account_number,
            "account_type": account.account_type,
            "balance": account.get_balance(),
            "status": account.status,
        }

    def deposit_money(self, account_number, amount):
        """Deposit money into an active account and return the updated balance."""
        account = self.get_account(account_number)
        account.deposit(amount)
        self.record_transaction(account.account_number, "Deposit", amount, "Cash deposit")
        storage.save_accounts(self.accounts, self.accounts_file)
        storage.save_transactions(self.transactions, self.transactions_file)
        return account.get_balance()

    def withdraw_money(self, account_number, amount):
        """Withdraw money from an active account and return the updated balance."""
        account = self.get_account(account_number)
        account.withdraw(amount)
        self.record_transaction(account.account_number, "Withdrawal", amount, "Cash withdrawal")
        storage.save_accounts(self.accounts, self.accounts_file)
        storage.save_transactions(self.transactions, self.transactions_file)
        return account.get_balance()

    def transfer_funds(self, sender_account_number, receiver_account_number, amount):
        """Transfer money between two active accounts without partial updates."""
        sender = self.get_account(sender_account_number)
        receiver = self.get_account(receiver_account_number)

        if sender.account_number == receiver.account_number:
            raise ValueError("Sender and receiver accounts must be different.")

        if not sender.is_active():
            raise ValueError("Sender account is closed.")

        if not receiver.is_active():
            raise ValueError("Receiver account is closed.")

        if not math.isfinite(amount) or amount <= 0:
            raise ValueError("Transfer amount must be greater than zero.")

        if sender.get_balance() - float(amount) < SavingsAccount.MINIMUM_BALANCE:
            raise ValueError(
                f"Insufficient balance. Sender must maintain a minimum balance of ₹{SavingsAccount.MINIMUM_BALANCE:.2f}."
            )

        # Perform updates only after all validations succeed
        sender.withdraw(amount)
        receiver.deposit(amount)
        self.record_transaction(
            sender.account_number,
            "Transfer Out",
            amount,
            f"Transferred to {receiver.account_number}",
        )
        self.record_transaction(
            receiver.account_number,
            "Transfer In",
            amount,
            f"Received from {sender.account_number}",
        )
        storage.save_accounts(self.accounts, self.accounts_file)
        storage.save_transactions(self.transactions, self.transactions_file)
        return sender.get_balance(), receiver.get_balance()

    def get_transaction_history(self, account_number):
        """Return the list of transactions for a valid account."""
        account = self.get_account(account_number)
        return self.transactions.get(account.account_number, [])

    def withdraw_closing_balance(self, account_number):
        """Withdraw remaining balance to bring an account to ₹0.00 before closure."""
        account = self.get_account(account_number)
        withdrawn_amount = account.withdraw_all_for_closure()
        if withdrawn_amount > 0:
            self.record_transaction(
                account.account_number,
                "Withdrawal",
                withdrawn_amount,
                "Final balance withdrawal for account closure",
            )
            storage.save_accounts(self.accounts, self.accounts_file)
            storage.save_transactions(self.transactions, self.transactions_file)
        return withdrawn_amount

    def close_account(self, account_number):
        """Close an active account only if its balance is ₹0.00."""
        account = self.get_account(account_number)
        if not account.is_active():
            raise ValueError("Account is already closed.")
        if account.get_balance() != 0:
            raise ValueError(
                f"Account closure is only allowed when the balance is ₹0.00. "
                f"Current balance: ₹{account.get_balance():.2f}"
            )
        account.close_account()
        storage.save_accounts(self.accounts, self.accounts_file)
        return account
