"""
account.py - Defines the base Account class with encapsulation for account balance.
"""

import math


class Account:
    """Base class representing a bank account."""

    def __init__(self, account_number, customer_id, account_type, initial_balance=0.0, status="Active"):
        """Initialize an Account with account number, customer ID, type, balance, and status."""
        self.account_number = account_number
        self.customer_id = customer_id
        self.account_type = account_type
        # Private attribute to demonstrate encapsulation
        self.__balance = float(initial_balance)
        self.status = status

    def get_balance(self):
        """Return the current account balance."""
        return self.__balance

    def is_active(self):
        """Return True if the account status is Active."""
        return self.status == "Active"

    def deposit(self, amount):
        """Add money to the account after basic validation."""
        if not self.is_active():
            raise ValueError("Cannot deposit into a closed account.")
        if not math.isfinite(amount) or amount <= 0:
            raise ValueError("Deposit amount must be greater than zero.")
        self.__balance = round(self.__balance + float(amount), 2)

    def withdraw(self, amount):
        """Subtract money from the account after checking balance."""
        if not self.is_active():
            raise ValueError("Cannot withdraw from a closed account.")
        if not math.isfinite(amount) or amount <= 0:
            raise ValueError("Withdrawal amount must be greater than zero.")
        if amount > self.__balance:
            raise ValueError("Insufficient balance.")
        self.__balance = round(self.__balance - float(amount), 2)

    def withdraw_all_for_closure(self):
        """Withdraw the entire remaining balance so the account can be closed."""
        if not self.is_active():
            raise ValueError("Account is already closed.")
        remaining = self.__balance
        self.__balance = 0.0
        return remaining

    def close_account(self):
        """Mark the account as Closed if the balance is zero."""
        if not self.is_active():
            raise ValueError("Account is already closed.")
        if self.__balance != 0:
            raise ValueError("Account can only be closed when the balance is ₹0.00.")
        self.status = "Closed"
