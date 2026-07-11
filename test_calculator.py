import pytest
from calculator import calculate_telecom_tax

def test_tax_calculation():
    result = calculate_telecom_tax(100)
    assert result == 18