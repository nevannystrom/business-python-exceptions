# Business-Python-Exceptions

## Exercise Descriptions

### Exercise 1 – Handling Invalid Sales Data Input
The program prompts the user to enter the number of units sold (integer) and the price per unit (float). It uses a reusable validation function with try/except and an infinite loop to ensure valid numeric input. Once valid data is entered, it calculates and prints the total revenue.

### Exercise 2 – Inventory Quantity Checker with Error Handling
The program prompts the user for current inventory level and minimum reorder threshold (integers). It uses try/except to handle invalid inputs and includes a ZeroDivisionError check when calculating inventory percentage. A reorder alert is printed if inventory falls below the threshold.

### Exercise 3 – Customer Age Verification for Marketing Campaigns
The program asks for a customer’s age (integer) and determines eligibility for age-restricted promotions (18+). It uses a validation function with try/except to handle invalid input and demonstrates NameError handling when a required variable is not defined.

### Exercise 4 – Financial Ratio Calculator with Defensive Programming
The program calculates a business’s profit margin ratio (profit / revenue). It uses try/except/else to handle ValueError and ZeroDivisionError, and loops until valid float inputs are provided. The final ratio is printed as a percentage.

### Exercise 5 – Employee Salary Adjustment Simulator
The program prompts for an employee’s current salary and adjustment percentage (floats). It uses a helper validation function with try/except for robust input handling, checks that the percentage is between 0 and 100, and calculates the adjusted salary.