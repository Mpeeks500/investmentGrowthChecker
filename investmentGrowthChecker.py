# This function checks the growth of an investment based on the present value, future value, interest rate, and number of periods.
# Uses the Time Value of Money formula to calculate the expected future value and compares it with the provided future value.
# (PV) = (FV) / (1 + i)^n
# Where: PV = Present Value, FV = Future Value, i = Interest Rate, n = Number of Periods
# Returns True if the investment grows as expected, otherwise returns False.

def growth_checker(present_value, future_value, interest_rate, number_of_periods):
    
    # Validate input values
    if present_value <= 0:
        print("Error: Present value must be greater than 0.")
        exit(1)

    if future_value <= 0:
        print("Error: Future value must be greater than 0.")
        exit(1)

    if interest_rate < 0:
        print("Error: Interest rate cannot be negative.")
        exit(1)

    if number_of_periods <= 0:
        print("Error: Number of periods must be a positive integer.")
        exit(1)

    # Calculate expected future value using the Time Value of Money formula
    expected_future_value = present_value * (1 + interest_rate) ** number_of_periods

    # Compare the expected future value with the provided future value
    if abs(expected_future_value - future_value) < 1e-9:  # Using a small epsilon for floating-point comparison
        return True
    else:
        return False