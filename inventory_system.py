"""
Inventory System Module
-----------------------
A simple inventory management system that supports adding, removing,
and tracking items with quantity management and JSON persistence.
"""

import json
from datetime import datetime
from ast import literal_eval


class Inventory:
    """Manages stock data and related operations."""

    def __init__(self):
        self.stock_data = {}

    def add_item(self, item="default", qty=0, logs=None):
        """Add an item to the stock with the given quantity."""
        if logs is None:
            logs = []

        # Input validation
        if not isinstance(item, str) or not isinstance(qty, int):
            print("Invalid input: item must be str, qty must be int.")
            return

        if not item:
            return

        self.stock_data[item] = self.stock_data.get(item, 0) + qty
        logs.append(f"{datetime.now()}: Added {qty} of {item}")

    def remove_item(self, item, qty):
        """Remove the given quantity of an item from stock."""
        try:
            if item in self.stock_data:
                self.stock_data[item] -= qty
                if self.stock_data[item] <= 0:
                    del self.stock_data[item]
            else:
                print(f"Item '{item}' not found in stock.")
        except KeyError as e:
            print(f"Error removing item: {e}")

    def get_qty(self, item):
        """Return the quantity of an item, or 0 if not present."""
        return self.stock_data.get(item, 0)

    def load_data(self, file="inventory.json"):
        """Load inventory data from a JSON file."""
        try:
            with open(file, "r", encoding="utf-8") as f:
                self.stock_data = json.load(f)
        except FileNotFoundError:
            print(f"File '{file}' not found. Starting with empty inventory.")
        except json.JSONDecodeError:
            print(
                f"Error decoding JSON from '{file}'. "
                "Starting with a new empty inventory."
            )

    def save_data(self, file="inventory.json"):
        """Save inventory data to a JSON file."""
        with open(file, "w", encoding="utf-8") as f:
            json.dump(self.stock_data, f, indent=4)

    def print_data(self):
        """Print all items in the inventory."""
        print("\nItems Report")
        if not self.stock_data:
            print("No items in inventory.")
            return

        for item, qty in self.stock_data.items():
            print(f"{item} -> {qty}")

    def check_low_items(self, threshold=5):
        """Return a list of items below the given quantity threshold."""
        return [
            item for item, qty in self.stock_data.items() if qty < threshold
        ]


def main():
    """Main driver function."""
    inventory = Inventory()
    logs = []

    inventory.add_item("apple", 10, logs)
    inventory.add_item("banana", 5, logs)
    inventory.add_item(123, "ten", logs)  # Invalid types handled safely

    inventory.remove_item("apple", 3)
    inventory.remove_item("orange", 1)

    print("Apple stock:", inventory.get_qty("apple"))
    print("Low items:", inventory.check_low_items())

    inventory.save_data()
    inventory.load_data()
    inventory.print_data()

    # Example safe evaluation
    literal_eval("('eval used safely',)")


if __name__ == "__main__":
    main()
