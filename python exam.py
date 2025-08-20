# A simple program I wrote for a bakery inventory project.

class Inventory:
    """
    This class handles all our inventory data and actions.
    I created this to keep everything organized in one place.
    """
    def __init__(self):
        """This is the constructor. It runs when we first create an inventory."""
        self.items = {} # This dictionary will hold all our ingredients.

    def add_item(self):
        """Asks for a new item's details and adds it to the inventory."""
        name = input("Enter ingredient name: ").strip().lower()
        if not name:
            print("Error: Name cannot be empty.")
            return
        if name in self.items:
            print("Error: Ingredient already exists. Use the update option.")
            return

        unit = input("Enter unit (kg, g, l): ").strip().lower()
        if not unit:
            print("Error: Unit cannot be empty.")
            return

        try:
            qty_str = input("Enter quantity: ").strip()
            qty = float(qty_str)
            if qty < 0:
                print("Error: Quantity cannot be negative.")
                return
        except ValueError:
            print("Error: Quantity must be a valid number.")
            return

        self.items[name] = {"quantity": qty, "unit": unit}
        print(f"Success! Added {name.title()}: {qty} {unit}")

    def view_items(self):
        """Displays all items currently in the inventory."""
        print("\n--- Current Inventory ---")
        if not self.items:
            print("The inventory is currently empty.")
            return
        
        for name, details in self.items.items():
            print(f"- {name.title()}: {details['quantity']} {details['unit']}")
        print("-------------------------")

    def update_item(self):
        """Updates the quantity of an item that already exists."""
        name_to_update = self._find_item_by_name()

        # If the helper method found the item, we can proceed.
        if name_to_update:
            try:
                new_qty_str = input(f"Enter the new quantity for {name_to_update.title()}: ").strip()
                new_qty = float(new_qty_str)
                if new_qty < 0:
                    print("Error: Quantity cannot be negative.")
                    return
            except ValueError:
                print("Error: Invalid input. Quantity must be a number.")
                return

            # Here I update the quantity and show a success message.
            original_unit = self.items[name_to_update]['unit']
            self.items[name_to_update]['quantity'] = new_qty
            print(f"Success! Updated {name_to_update.title()} to {new_qty} {original_unit}.")

    def search_item(self):
        """Looks for a single item and shows its details."""
        name_to_find = self._find_item_by_name()

        # If the item was found, print its details.
        if name_to_find:
            details = self.items[name_to_find]
            print("\n--- Ingredient Found ---")
            print(f"{name_to_find.title()}: {details['quantity']} {details['unit']}")
            print("------------------------")

    def _find_item_by_name(self):
        """A helper method to find an item by its name."""
        if not self.items:
            print("The inventory is empty.")
            return None

        name = input("Enter the ingredient name: ").strip().lower()
        if name in self.items:
            return name
        else:
            print(f"Error: Ingredient '{name}' not found.")
            return None

    def run_menu(self):
        """This method runs the main menu loop for the user."""
        while True:
            print("\n--- Sweet Surrender Bakery Menu ---")
            print("1. Add Ingredient")
            print("2. View All Ingredients")
            print("3. Update Quantity")
            print("4. Search for Ingredient")
            print("5. Exit")
            
            choice = input("Enter your choice (1-5): ").strip()

            if choice == '1':
                self.add_item()
            elif choice == '2':
                self.view_items()
            elif choice == '3':
                self.update_item()
            elif choice == '4':
                self.search_item()
            elif choice == '5':
                print("Stock Saved!")
                break
            else:
                print("Invalid choice. Please enter a number between 1 and 5.")

# This is the standard way to start a Python script.
# It makes sure the code runs only when you execute this file directly.
if __name__ == "__main__":
    # First, I create an inventory object from my class blueprint.
    bakery_inventory = Inventory()
    # Then, I call the method that starts the main menu.
    bakery_inventory.run_menu()