"""
savings_account.py - Defines SavingsAccount inheriting from Account.
Enforces the minimum balance rule of ₹500.
"""

import math
from account import Account


class SavingsAccount(Account):
    """Represents a Savings Account with a ₹500 minimum balance requirement."""

    MINIMUM_BALANCE = 500.0

    def __init__(self, account_number, customer_id, initial_balance=500.0, status="Active"):
        """Initialize a SavingsAccount using the parent Account constructor."""
        super().__init__(account_number, customer_id, "Savings", initial_balance, status)

    def withdraw(self, amount):
        """Withdraw money only if the ₹500 minimum balance is maintained."""
        if not self.is_active():
            raise ValueError("Cannot withdraw from a closed account.")
        if not math.isfinite(amount) or amount <= 0:
            raise ValueError("Withdrawal amount must be greater than zero.")
        if self.get_balance() - float(amount) < self.MINIMUM_BALANCE:
            raise ValueError(
                f"Insufficient balance. A minimum balance of ₹{self.MINIMUM_BALANCE:.2f} must be maintained."
            )
        super().withdraw(amount)
