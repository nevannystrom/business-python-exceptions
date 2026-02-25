# Function to validate float input
def get_valid_float(prompt):
    while True:
        try:
            value = float(input(prompt).strip())
            return value
        except ValueError:
            print("Invalid input. Please enter a numeric value.")

def main():
    # Get valid salary
    current_salary = get_valid_float("Enter current salary: ")

    # Get valid adjustment percentage
    while True:
        adjustment_percentage = get_valid_float("Enter adjustment percentage (0–100): ")

        if adjustment_percentage < 0:
            print("Adjustment percentage cannot be negative.")
        elif adjustment_percentage > 100:
            print("Adjustment percentage cannot exceed 100.")
        else:
            break

    # Calculate new salary
    new_salary = current_salary * (1 + adjustment_percentage / 100)

    # Display result
    print(f"\nNew salary: ${new_salary:.2f}")

main()