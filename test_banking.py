"""
test_banking.py - Automated tests for all 14 required banking scenarios
using Python's built-in unittest and tempfile modules.
"""

import os
import tempfile
import unittest
from bank import Bank


class TestBankingSystem(unittest.TestCase):
    """Tests core banking workflows and validation rules."""

    def setUp(self):
        """Create a temporary directory and fresh Bank instance for each test."""
        self.temp_dir = tempfile.TemporaryDirectory()
        self.customers_file = os.path.join(self.temp_dir.name, "customers.txt")
        self.accounts_file = os.path.join(self.temp_dir.name, "accounts.txt")
        self.transactions_file = os.path.join(self.temp_dir.name, "transactions.txt")
        self.bank = Bank(self.customers_file, self.accounts_file, self.transactions_file)

    def tearDown(self):
        """Clean up temporary files after each test."""
        self.temp_dir.cleanup()

    def test_01_customer_registration(self):
        """1. Test customer registration creates a unique customer record."""
        cust1 = self.bank.register_customer("Rahul Sharma", 24, "9876543210")
        cust2 = self.bank.register_customer("Priya Nair", 26, "9123456780")
        self.assertEqual(cust1.customer_id, "CUST1001")
        self.assertEqual(cust2.customer_id, "CUST1002")
        self.assertEqual(cust1.name, "Rahul Sharma")

    def test_02_account_creation(self):
        """2. Test savings account creation with minimum ₹500 initial deposit."""
        cust = self.bank.register_customer("Rahul Sharma", 24, "9876543210")
        acc = self.bank.create_account(cust.customer_id, 1500)
        self.assertEqual(acc.account_number, "ACC1001")
        self.assertEqual(acc.get_balance(), 1500.0)
        self.assertEqual(acc.status, "Active")

        with self.assertRaises(ValueError):
            self.bank.create_account(cust.customer_id, 400)

    def test_03_successful_deposit(self):
        """3. Test depositing a valid positive amount updates the balance."""
        cust = self.bank.register_customer("Rahul Sharma", 24, "9876543210")
        acc = self.bank.create_account(cust.customer_id, 1000)
        updated = self.bank.deposit_money(acc.account_number, 500)
        self.assertEqual(updated, 1500.0)

    def test_04_successful_withdrawal(self):
        """4. Test withdrawing money while maintaining ₹500 minimum balance."""
        cust = self.bank.register_customer("Rahul Sharma", 24, "9876543210")
        acc = self.bank.create_account(cust.customer_id, 2000)
        updated = self.bank.withdraw_money(acc.account_number, 1000)
        self.assertEqual(updated, 1000.0)

    def test_05_successful_fund_transfer(self):
        """5. Test transferring money between two active accounts."""
        c1 = self.bank.register_customer("Rahul Sharma", 24, "9876543210")
        c2 = self.bank.register_customer("Priya Nair", 26, "9123456780")
        acc1 = self.bank.create_account(c1.customer_id, 2500)
        acc2 = self.bank.create_account(c2.customer_id, 1000)

        sender_bal, receiver_bal = self.bank.transfer_funds(acc1.account_number, acc2.account_number, 1000)
        self.assertEqual(sender_bal, 1500.0)
        self.assertEqual(receiver_bal, 2000.0)

    def test_06_insufficient_balance(self):
        """6. Test withdrawal or transfer exceeding available balance fails."""
        c1 = self.bank.register_customer("Rahul Sharma", 24, "9876543210")
        c2 = self.bank.register_customer("Priya Nair", 26, "9123456780")
        acc1 = self.bank.create_account(c1.customer_id, 1000)
        acc2 = self.bank.create_account(c2.customer_id, 1000)

        with self.assertRaises(ValueError):
            self.bank.withdraw_money(acc1.account_number, 1500)
        with self.assertRaises(ValueError):
            self.bank.transfer_funds(acc1.account_number, acc2.account_number, 1500)

        # Neither balance should change after failed operations
        self.assertEqual(acc1.get_balance(), 1000.0)
        self.assertEqual(acc2.get_balance(), 1000.0)

    def test_07_withdrawal_below_minimum_balance(self):
        """7. Test withdrawal that drops balance below ₹500 is rejected."""
        cust = self.bank.register_customer("Rahul Sharma", 24, "9876543210")
        acc = self.bank.create_account(cust.customer_id, 1000)

        with self.assertRaises(ValueError):
            self.bank.withdraw_money(acc.account_number, 600)
        self.assertEqual(acc.get_balance(), 1000.0)

    def test_08_negative_deposit_amount(self):
        """8. Test zero and negative deposit amounts are rejected."""
        cust = self.bank.register_customer("Rahul Sharma", 24, "9876543210")
        acc = self.bank.create_account(cust.customer_id, 1000)

        with self.assertRaises(ValueError):
            self.bank.deposit_money(acc.account_number, -200)
        with self.assertRaises(ValueError):
            self.bank.deposit_money(acc.account_number, 0)
        self.assertEqual(acc.get_balance(), 1000.0)

    def test_09_invalid_account_number(self):
        """9. Test operations with a non-existent account number raise ValueError."""
        with self.assertRaises(ValueError):
            self.bank.balance_enquiry("ACC9999")
        with self.assertRaises(ValueError):
            self.bank.deposit_money("ACC9999", 500)

    def test_10_transfer_to_same_account(self):
        """10. Test transferring to the same account is rejected."""
        cust = self.bank.register_customer("Rahul Sharma", 24, "9876543210")
        acc = self.bank.create_account(cust.customer_id, 2000)

        with self.assertRaises(ValueError):
            self.bank.transfer_funds(acc.account_number, acc.account_number, 500)
        self.assertEqual(acc.get_balance(), 2000.0)

    def test_11_account_closure_with_remaining_balance(self):
        """11. Test closing an account with remaining balance fails."""
        cust = self.bank.register_customer("Rahul Sharma", 24, "9876543210")
        acc = self.bank.create_account(cust.customer_id, 1000)

        with self.assertRaises(ValueError):
            self.bank.close_account(acc.account_number)
        self.assertEqual(acc.status, "Active")

    def test_12_successful_account_closure_with_zero_balance(self):
        """12. Test account closes when balance is ₹0 and blocks further transactions."""
        cust = self.bank.register_customer("Rahul Sharma", 24, "9876543210")
        acc = self.bank.create_account(cust.customer_id, 1000)

        self.bank.withdraw_closing_balance(acc.account_number)
        self.assertEqual(acc.get_balance(), 0.0)

        closed = self.bank.close_account(acc.account_number)
        self.assertEqual(closed.status, "Closed")

        with self.assertRaises(ValueError):
            self.bank.deposit_money(acc.account_number, 500)
        with self.assertRaises(ValueError):
            self.bank.withdraw_money(acc.account_number, 100)

    def test_13_transaction_history(self):
        """13. Test transaction history records deposits, withdrawals, and transfers."""
        c1 = self.bank.register_customer("Rahul Sharma", 24, "9876543210")
        c2 = self.bank.register_customer("Priya Nair", 26, "9123456780")
        acc1 = self.bank.create_account(c1.customer_id, 2000)
        acc2 = self.bank.create_account(c2.customer_id, 1000)

        self.bank.deposit_money(acc1.account_number, 500)
        self.bank.withdraw_money(acc1.account_number, 300)
        self.bank.transfer_funds(acc1.account_number, acc2.account_number, 700)

        history1 = self.bank.get_transaction_history(acc1.account_number)
        history2 = self.bank.get_transaction_history(acc2.account_number)

        self.assertEqual(len(history1), 4)
        self.assertEqual(history1[0]["type"], "Deposit")
        self.assertEqual(history1[1]["type"], "Deposit")
        self.assertEqual(history1[2]["type"], "Withdrawal")
        self.assertEqual(history1[3]["type"], "Transfer Out")

        self.assertEqual(len(history2), 2)
        self.assertEqual(history2[1]["type"], "Transfer In")

    def test_14_data_persistence_after_restart(self):
        """14. Test records persist in TXT files after restarting Bank."""
        cust = self.bank.register_customer("Rahul Sharma", 24, "9876543210")
        acc = self.bank.create_account(cust.customer_id, 2000)
        self.bank.deposit_money(acc.account_number, 500)

        # Simulate application restart by creating a new Bank instance reading the same files
        restarted_bank = Bank(self.customers_file, self.accounts_file, self.transactions_file)
        self.assertIn(cust.customer_id, restarted_bank.customers)
        self.assertIn(acc.account_number, restarted_bank.accounts)

        details = restarted_bank.balance_enquiry(acc.account_number)
        self.assertEqual(details["customer_name"], "Rahul Sharma")
        self.assertEqual(details["balance"], 2500.0)

        history = restarted_bank.get_transaction_history(acc.account_number)
        self.assertEqual(len(history), 2)


if __name__ == "__main__":
    unittest.main(verbosity=2)
