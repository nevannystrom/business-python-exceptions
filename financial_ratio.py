# Loop until valid financial inputs are provided
while True:
    try:
        profit = float(input("Enter total profit: ").strip())
        revenue = float(input("Enter total revenue: ").strip())

        ratio = profit / revenue
    except ValueError:
        pass  # Silent reprompt for invalid numeric input

    except ZeroDivisionError:
        print("Revenue cannot be zero.")

    else:
        print(f"\nProfit margin ratio: {ratio * 100:.2f}%")
        break