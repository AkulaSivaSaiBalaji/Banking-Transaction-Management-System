"""
customer.py - Defines the Customer class to store customer details.
"""


class Customer:
    """Represents a bank customer with basic personal details."""

    def __init__(self, customer_id, name, age, phone):
        """Initialize a Customer object with ID, name, age, and phone number."""
        self.customer_id = customer_id
        self.name = name
        self.age = age
        self.phone = phone

    def display_details(self):
        """Print customer details in a readable format."""
        print(f"Customer ID : {self.customer_id}")
        print(f"Name        : {self.name}")
        print(f"Age         : {self.age}")
        print(f"Phone       : {self.phone}")
