"""
storage.py - Handles reading and writing customer, account, and transaction records
using simple pipe-delimited TXT files.
"""

import os
from customer import Customer
from savings_account import SavingsAccount

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DEFAULT_CUSTOMERS_FILE = os.path.join(BASE_DIR, "customers.txt")
DEFAULT_ACCOUNTS_FILE = os.path.join(BASE_DIR, "accounts.txt")
DEFAULT_TRANSACTIONS_FILE = os.path.join(BASE_DIR, "transactions.txt")


def load_customers(filename=DEFAULT_CUSTOMERS_FILE):
    """Read customer records from a TXT file and return a dictionary of Customer objects."""
    customers = {}
    if not os.path.exists(filename):
        return customers

    try:
        with open(filename, "r", encoding="utf-8") as file:
            for line in file:
                line = line.strip()
                if not line:
                    continue
                parts = line.split("|")
                if len(parts) == 4:
                    customer_id, name, age_str, phone = parts
                    customers[customer_id] = Customer(customer_id, name, int(age_str), phone)
    except (OSError, ValueError) as error:
        print(f"Warning: Could not load some customer records ({error}).")
    return customers


def save_customers(customers, filename=DEFAULT_CUSTOMERS_FILE):
    """Write all customer records to a TXT file."""
    try:
        with open(filename, "w", encoding="utf-8") as file:
            for customer in customers.values():
                line = f"{customer.customer_id}|{customer.name}|{customer.age}|{customer.phone}\n"
                file.write(line)
    except OSError as error:
        print(f"Error: Could not save customer records ({error}).")


def load_accounts(filename=DEFAULT_ACCOUNTS_FILE):
    """Read account records from a TXT file and return a dictionary of Account objects."""
    accounts = {}
    if not os.path.exists(filename):
        return accounts

    try:
        with open(filename, "r", encoding="utf-8") as file:
            for line in file:
                line = line.strip()
                if not line:
                    continue
                parts = line.split("|")
                if len(parts) == 5:
                    account_number, customer_id, account_type, balance_str, status = parts
                    if account_type == "Savings":
                        account = SavingsAccount(
                            account_number,
                            customer_id,
                            float(balance_str),
                            status,
                        )
                    else:
                        account = SavingsAccount(
                            account_number,
                            customer_id,
                            float(balance_str),
                            status,
                        )
                    accounts[account_number] = account
    except (OSError, ValueError) as error:
        print(f"Warning: Could not load some account records ({error}).")
    return accounts


def save_accounts(accounts, filename=DEFAULT_ACCOUNTS_FILE):
    """Write all account records to a TXT file."""
    try:
        with open(filename, "w", encoding="utf-8") as file:
            for account in accounts.values():
                line = (
                    f"{account.account_number}|{account.customer_id}|"
                    f"{account.account_type}|{account.get_balance():.2f}|{account.status}\n"
                )
                file.write(line)
    except OSError as error:
        print(f"Error: Could not save account records ({error}).")


def load_transactions(filename=DEFAULT_TRANSACTIONS_FILE):
    """Read transaction records from a TXT file and return a dictionary grouped by account."""
    transactions = {}
    if not os.path.exists(filename):
        return transactions

    try:
        with open(filename, "r", encoding="utf-8") as file:
            for line in file:
                line = line.strip()
                if not line:
                    continue
                parts = line.split("|")
                if len(parts) == 6:
                    account_number, date_str, time_str, txn_type, amount_str, description = parts
                    entry = {
                        "date": date_str,
                        "time": time_str,
                        "type": txn_type,
                        "amount": float(amount_str),
                        "description": description,
                    }
                    if account_number not in transactions:
                        transactions[account_number] = []
                    transactions[account_number].append(entry)
    except (OSError, ValueError) as error:
        print(f"Warning: Could not load some transaction records ({error}).")
    return transactions


def save_transactions(transactions, filename=DEFAULT_TRANSACTIONS_FILE):
    """Write all transaction records to a TXT file."""
    try:
        with open(filename, "w", encoding="utf-8") as file:
            for account_number, txn_list in transactions.items():
                for txn in txn_list:
                    line = (
                        f"{account_number}|{txn['date']}|{txn['time']}|"
                        f"{txn['type']}|{txn['amount']:.2f}|{txn['description']}\n"
                    )
                    file.write(line)
    except OSError as error:
        print(f"Error: Could not save transaction records ({error}).")
