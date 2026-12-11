import importlib.util
import inspect
import unittest
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path

# This test suite validates the investment growth checker's four-argument interface and behavior.

# Setting up the test class to load the investment growth checker module dynamically and run various tests on its functions. The tests include checking for public functions, validating growth calculations, and ensuring that edge cases are handled properly.
class InvestmentGrowthCheckerTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        project_dir = Path(__file__).resolve().parent
        candidates = [
            # In case the module is named differently, we check for several common naming conventions
            project_dir / "investmentGrowthChecker.py",
            project_dir / "InvestmentGrowthChecker.py",
            project_dir / "investment_growth_checker.py",
            project_dir / "igc.py",
        ]

        # Looping through the list of candidates, and a fallback to the first .py file in the directory if none of the candidates are found. This ensures that the test suite can still run even if the module is named differently or located in a different file.
        module_path = next((path for path in candidates if path.is_file()), None)
        if module_path is None:
            python_files = [
                path for path in project_dir.glob("*.py")
                if path.name.lower() not in {"igcunittests.py", "test_igc.py", "igcunit_tests.py"}
            ]
            if python_files:
                module_path = python_files[0]

        # Error Message if the module path is still None after checking candidates and fallback. This prevents the test suite from running without a valid module to test against.
        if module_path is None:
            raise unittest.SkipTest("investmentGrowthChecker source file was not found")

        # Dynamically loading the module using importlib to allow for testing of its functions and classes. This approach enables the test suite to work with different module names and locations without hardcoding the import statement.
        spec = importlib.util.spec_from_file_location("investment_growth_checker", module_path)
        cls.module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(cls.module)

    # Helper method to retrieve public functions from the loaded module.
    def public_functions(self):
        return [
            (name, function)
            for name, function in vars(self.module).items()
            if callable(function)
            and not name.startswith("_")
            and inspect.isfunction(function)
        ]

    # Test to ensure that the module loads correctly and exposes at least one callable function or class. This is a basic sanity check to confirm that the module is structured as expected and can be interacted with programmatically.
    def test_module_loads_and_exposes_a_callable(self):
        functions = self.public_functions()
        classes = [
            value for value in vars(self.module).values()
            if inspect.isclass(value) and value.__module__ == self.module.__name__
        ]
        self.assertTrue(functions or classes, "No public functions or classes were found")

    # Helper method to retrieve the growth_checker function from the loaded module. This method checks that the function exists and is callable, which is essential for the subsequent tests that validate its behavior and interface.
    def get_growth_checker(self):
        growth_checker = getattr(self.module, "growth_checker", None)
        self.assertTrue(
            inspect.isfunction(growth_checker),
            "The growth_checker function is not available",
        )
        return growth_checker

    # Test to ensure that the growth_checker function requires exactly four named arguments. This test checks the function's signature to confirm that it matches the expected interface, which is crucial for consistent usage and integration with other components.
    def test_growth_checker_requires_four_named_arguments(self):
        parameters = list(inspect.signature(self.get_growth_checker()).parameters.values())
        expected_names = [
            "present_value",
            "future_value",
            "interest_rate",
            "number_of_periods",
        ]

        self.assertEqual([parameter.name for parameter in parameters], expected_names)
        self.assertTrue(
            all(
                parameter.default is inspect.Parameter.empty
                and parameter.kind in (
                    inspect.Parameter.POSITIONAL_ONLY,
                    inspect.Parameter.POSITIONAL_OR_KEYWORD,
                )
                for parameter in parameters
            ),
            "All four arguments must be required positional arguments",
        )

    # Test to ensure that the growth_checker function correctly identifies when an investment grows as expected based on the compound interest formula. This test uses known values for principal, interest rate, and number of periods to calculate the expected future value and verifies that the function returns True for a matching future value and False for a slightly higher future value.
    def test_growth_checker_matches_compound_interest(self):
        growth_checker = self.get_growth_checker()
        principal = 1000
        interest_rate = 0.05
        number_of_periods = 10
        future_value = principal * (1 + interest_rate) ** number_of_periods

        self.assertTrue(
            growth_checker(principal, future_value, interest_rate, number_of_periods)
        )
        self.assertFalse(
            growth_checker(principal, future_value + 1, interest_rate, number_of_periods)
        )

    # Make sure zero interest rate preserves the principal. This test checks that when the interest rate is zero, the future value remains equal to the present value, and any deviation from this expected outcome is correctly identified as a failure.
    def test_zero_interest_preserves_principal(self):
        growth_checker = self.get_growth_checker()

        self.assertTrue(growth_checker(2500, 2500, 0, 10))
        self.assertFalse(growth_checker(2500, 2501, 0, 10))

    # Make sure nonpositive periods are rejected with an appropriate error message. This test checks that the function raises a SystemExit exception and prints the correct error message when the number of periods is zero or negative, ensuring that the input validation logic is functioning as intended.
    def test_nonpositive_periods_are_rejected(self):
        growth_checker = self.get_growth_checker()

        for number_of_periods in (0, -5):
            with self.subTest(number_of_periods=number_of_periods):
                output = StringIO()
                with redirect_stdout(output):
                    with self.assertRaises(SystemExit):
                        growth_checker(2500, 2500, 0.05, number_of_periods)
                self.assertEqual(
                    output.getvalue().strip(),
                    "Error: Number of periods must be a positive integer.",
                )


if __name__ == "__main__":
    unittest.main()