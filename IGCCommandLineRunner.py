# Script to run the investment growth checker from the command line
# Prints the result of the comparison to indicate whether the investment grows as expected or not.
import argparse
from investmentGrowthChecker import growth_checker

# Argument parser to handle command line inputs
parser = argparse.ArgumentParser()
parser.add_argument("present_value", type=float, help="Present value")
parser.add_argument("future_value", type=float, help="Future value")
parser.add_argument("interest_rate", type=float, help="Interest rate")
parser.add_argument("number_of_periods", type=int, help="Number of periods")

args = parser.parse_args()

if __name__ == "__main__":
    if growth_checker(
        args.present_value,
        args.future_value,
        args.interest_rate,
        args.number_of_periods,
    ):
        print("The investment grows as expected.")
    else:
        print("The investment does not grow as expected.")