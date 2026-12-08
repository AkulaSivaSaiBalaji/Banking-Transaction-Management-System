# Banking Transaction Management System

## 1. Project Overview

The **Banking Transaction Management System** is a beginner-friendly, console-based Core Python application designed for an academic Computer Science project. It simulates everyday banking operations—such as customer registration, savings account creation, deposits, withdrawals, fund transfers, balance enquiries, transaction history viewing, and account closure—while storing all records in simple TXT files so data persists across restarts.

---

## 2. Problem Statement

Banks manage multiple customers and handle daily account operations such as deposits, withdrawals, fund transfers, and balance enquiries. Without proper validation and atomic transaction rules, errors such as negative deposits, withdrawing below minimum balance, or partial fund transfers can cause inconsistent balances. This project provides a simple console-based Python banking application with clear validation, transaction logging, and TXT file storage.

---

## 3. Project Objectives

- Register new customers with unique customer IDs and validated personal details.
- Create savings accounts linked to existing customers with a minimum balance of ₹500.
- Support deposits, withdrawals, and fund transfers with strict pre-operation validation.
- Allow users to check account balances and view complete transaction histories.
- Support safe account closure only when the account balance is ₹0.00.
- Persist customer, account, and transaction records using TXT files so data is not lost on restart.

---

## 4. Features

1. **Customer Registration**: Registers a customer with name, age (18–120), and 10-digit phone number, generating a unique ID (`CUST1001`, `CUST1002`, etc.).
2. **Account Creation**: Creates a Savings Account for an existing customer with a unique account number (`ACC1001`, `ACC1002`, etc.) and minimum ₹500.00 initial deposit.
3. **Deposit Money**: Adds positive amounts to an active account and records the transaction.
4. **Withdraw Money**: Deducts money only if the account is active and retains at least ₹500.00 after withdrawal.
5. **Fund Transfer**: Transfers money between two different active accounts, ensuring sender retains at least ₹500.00 and updating neither account if validation fails.
6. **Balance Enquiry**: Displays customer name, account number, account type, current balance, and account status.
7. **Transaction History**: Displays date, time, type, amount, and description for all deposits, withdrawals, and transfers (preserved even after closure).
8. **Account Closure**: Allows closing an active account only at ₹0.00 balance (with optional final balance withdrawal and user confirmation) and blocks future transactions on closed accounts.
9. **TXT File Storage**: Automatically loads records on startup and saves updated records after every successful operation.

---

## 5. Technologies Used

- **Programming Language**: Python 3 (Core Python + built-in `datetime`, `os`, `math`, `unittest` modules)
- **Interface**: Console / Command-Line Interface (CLI)
- **Storage**: Plain text (`.txt`) pipe-delimited files
- **Version Control**: Git & GitHub

---

## 6. Python Concepts Used

1. **Variables and Data Types**: Strings, integers, floats, and booleans (`customer_id`, `age`, `balance`, `status`).
2. **Functions**: Modular menu handlers in `main.py` and file helper functions in `storage.py`.
3. **Dictionaries**: Storing customers (`self.customers`), accounts (`self.accounts`), and per-account transaction lists (`self.transactions`) for fast lookup.
4. **Classes and Objects**: `Customer`, `Account`, `SavingsAccount`, and `Bank`.
5. **Constructors (`__init__`)**: Initializing attributes when objects are created.
6. **Encapsulation**: Keeping `__balance` private inside `Account` and exposing `get_balance()`, `deposit()`, and `withdraw()`.
7. **Inheritance**: `SavingsAccount` inherits from `Account` using `super().__init__()` and overrides `withdraw()` to enforce the ₹500 minimum balance.
8. **Exception Handling**: Simple `try-except` blocks to handle invalid numeric inputs, banking rule errors (`ValueError`), and file I/O errors (`OSError`).
9. **Basic Python Modules**: Built-in `datetime`, `os`, `math`, and custom modules (`customer.py`, `account.py`, `savings_account.py`, `bank.py`, `storage.py`).
10. **TXT File Handling**: Reading and writing pipe-delimited records in `customers.txt`, `accounts.txt`, and `transactions.txt`.

---

## 7. Project Folder Structure

```text
Banking-Transaction-Management-System/
├── main.py              # Console menu and user interaction handlers
├── customer.py          # Customer class storing customer details
├── account.py           # Base Account class with encapsulated balance
├── savings_account.py   # SavingsAccount subclass enforcing ₹500 minimum balance
├── bank.py              # Core banking operations (deposit, withdraw, transfer, etc.)
├── storage.py           # TXT file read/write functions
├── test_banking.py      # Automated unit tests covering all 14 scenarios
├── customers.txt        # Stored customer records
├── accounts.txt         # Stored account records
├── transactions.txt     # Stored transaction history records
├── README.md            # Project documentation
└── .gitignore           # Excludes cache, IDE, and temporary files
```

---

## 8. Installation Requirements

- **Python 3.x** (tested on Python 3.12)
- No external libraries or database installations are required.

---

## 9. How to Run the Application

1. Clone the repository:
   ```bash
   git clone https://github.com/AkulaSivaSaiBalaji/Banking-Transaction-Management-System.git
   cd Banking-Transaction-Management-System
   ```
2. Run the application:
   ```bash
   python main.py
   ```
3. Run the automated test suite (optional):
   ```bash
   python test_banking.py
   ```

---

## 10. Sample Console Output

### Main Menu & Successful Operations

```text
========================================
BANKING TRANSACTION MANAGEMENT SYSTEM
========================================
1. Customer Registration
2. Create Account
3. Deposit Money
4. Withdraw Money
5. Fund Transfer
6. Balance Enquiry
7. Transaction History
8. Close Account
9. Exit

Enter your choice: 1

--- Customer Registration ---
Enter customer name: Rahul Sharma
Enter customer age: 24
Enter 10-digit phone number: 9876543210

Customer registered successfully!
Customer ID : CUST1001
Name        : Rahul Sharma
Age         : 24
Phone       : 9876543210

Enter your choice: 2

--- Create Savings Account ---
Enter Customer ID (e.g., CUST1001): CUST1001
Enter initial deposit amount (minimum ₹500): 2000

Savings account created successfully!
Account Number : ACC1001
Customer ID    : CUST1001
Account Type   : Savings
Balance        : ₹2000.00
Status         : Active

Enter your choice: 5

--- Fund Transfer ---
Enter Sender Account Number: ACC1001
Enter Receiver Account Number: ACC1002
Enter transfer amount: 700

Fund transfer successful!
Amount Transferred     : ₹700.00
Sender Updated Balance : ₹1500.00

Enter your choice: 7

--- Transaction History ---
Enter Account Number (e.g., ACC1001): ACC1001

Transaction History for ACC1001:
------------------------------------------------------------------------------
Date         Time       Type                 Amount  Description
------------------------------------------------------------------------------
2026-12-08   20:21:37   Deposit        ₹   2000.00  Initial deposit on account opening
2026-12-08   20:21:37   Deposit        ₹    500.00  Cash deposit
2026-12-08   20:21:37   Withdrawal     ₹    300.00  Cash withdrawal
2026-12-08   20:21:37   Transfer Out   ₹    700.00  Transferred to ACC1002
------------------------------------------------------------------------------
```

### Validation & Unsuccessful Transactions

```text
--- Deposit Money ---
Enter Account Number (e.g., ACC1001): ACC1001
Enter deposit amount: -100

Deposit failed: Deposit amount must be greater than zero.

--- Withdraw Money ---
Enter Account Number (e.g., ACC1001): ACC1001
Enter withdrawal amount: 1200

Withdrawal failed: Insufficient balance. A minimum balance of ₹500.00 must be maintained.

--- Fund Transfer ---
Enter Sender Account Number: ACC1001
Enter Receiver Account Number: ACC1001
Enter transfer amount: 100

Fund transfer failed: Sender and receiver accounts must be different.
```

---

## 11. Validation Rules

- Customer name must contain only letters and spaces and cannot be empty.
- Customer age must be between 18 and 120.
- Phone number must be exactly 10 digits.
- Customer ID and account number are uniquely generated.
- Accounts must exist before performing any operation.
- Initial deposit must be at least ₹500.00.
- Deposit, withdrawal, and transfer amounts must be greater than zero.
- Withdrawals and fund transfers must maintain a minimum balance of ₹500.00.
- Sender and receiver accounts in a fund transfer must be different and active.
- Closed accounts cannot perform deposits, withdrawals, or transfers.
- Account closure requires a ₹0.00 balance and explicit user confirmation.
- Invalid menu choices and non-numeric inputs are handled safely without crashing.

---

## 12. Future Improvements

- Support multiple account types (e.g., Current Account with different rules).
- Add customer search by name or phone number.
- Add PIN or password authentication for customer accounts.
- Export transaction history as formatted monthly statements.

---

## 13. GitHub Repository Link

https://github.com/AkulaSivaSaiBalaji/Banking-Transaction-Management-System
