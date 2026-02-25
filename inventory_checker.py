# Validate integer input
def get_valid_integer(prompt):
    while True:
        try:
            value = int(input(prompt).strip())
            if value < 0:
                print("Value cannot be negative.")
            else:
                return value
        except ValueError:
            print("Invalid input. Please enter a whole number.")

# Get valid inventory inputs
inventory_level = get_valid_integer("Enter current inventory level: ")
reorder_threshold = get_valid_integer("Enter minimum reorder threshold: ")

# Check inventory status
if inventory_level < reorder_threshold:
    print("\n Reorder Alert: Inventory is below the minimum threshold.")
else:
    print("\n Inventory level is sufficient.")

# Calculate percentage of threshold filled
try:
    percentage = (inventory_level / reorder_threshold) * 100
    print(f"Inventory is at {percentage:.2f}% of the reorder threshold.")
except ZeroDivisionError:
    print("Cannot calculate percentage because threshold cannot be zero.")