# Investment Growth Checker
A quick project to spin up my repository. Checks to see if the Time Value of Money Equation (excluding payments) is satisfied by the numbers entered.

investmentGrowthChecker.py includes the function growth_checker. It requires 4 arguments:
- Present Value (PV): The initial value of the investment (must be a positive number)
- Future Value (FV): The predicted future value of the investment (must be a positive number)
- Interest Rate (i): How much does the investment grow by per period (cannot be negative)
- Number of periods (n): How many periods does the investment for (must be a positive integer)

The function returns True if PV = FV / (1 + i)^(n) and False otherwise

IGCCommandLineRunner.py can be run from the command line and takes the same 4 arguments as above. It pulls growth_checker from investmentGrowthChecker.py and runs it using the 4 arguments in the order listed above. It prints a success statement and a failure statement based on whether growth_checker returns True or False.

IGCUnitTests.py has a few unit tests to ensure the growth_checker works as intended.
