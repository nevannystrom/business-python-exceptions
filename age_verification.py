# Uncomment the line below after testing the NameError simulation
eligibility_age = 18

# Function to validate customer age input
def get_customer_age(prompt):
    while True:
        try:
            age = int(input(prompt).strip())
            if age <= 0:
                print("Age must be a positive number.")
            else:
                return age
        except ValueError:
            print("Invalid input. Please enter a whole number.")

# Get valid age
customer_age = get_customer_age("Enter customer age: ")

# Check eligibility with NameError handling
try:
    if customer_age >= eligibility_age:
        print("Customer is eligible for the promotion.")
    else:
        print("Customer is not eligible for the promotion.")
except NameError:
    print("Eligibility age is not defined. Please define eligibility_age.")