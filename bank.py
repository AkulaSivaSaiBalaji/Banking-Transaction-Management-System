"""
bank.py - Contains the Bank class that manages customers, accounts, and transactions.
"""

from customer import Customer


class Bank:
    """Manages banking records and operations."""

    def __init__(self):
        """Initialize empty dictionaries for storing bank data."""
        self.customers = {}

    def generate_customer_id(self):
        """Generate a unique customer ID such as CUST1001."""
        next_number = 1001
        for existing_id in self.customers:
            if existing_id.startswith("CUST"):
                number_part = int(existing_id[4:])
                if number_part >= next_number:
                    next_number = number_part + 1
        return f"CUST{next_number}"

    def register_customer(self, name, age, phone):
        """Validate customer details, create a Customer object, and store it."""
        clean_name = name.strip()
        if not clean_name:
            raise ValueError("Customer name cannot be empty.")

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
        return new_customer
