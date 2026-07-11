# We import pytest to run our tests
import pytest
# We import our function from calculator.py file
from calculator import calculate_telecom_tax

# This is our unit test function
def test_tax_calculation():
    # We test with price = 100
    result = calculate_telecom_tax(100)
    
    # We check if the result is exactly 18
    # If result is 18, test PASSES. If not, test FAILS.
    assert result == 18