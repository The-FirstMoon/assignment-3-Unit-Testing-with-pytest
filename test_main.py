
import pytest
from main import calculate_average



def test_normal_average():
    assert calculate_average([10, 20, 30]) == 20



def test_single_number():
    assert calculate_average([50]) == 50


def test_decimal_average():
    assert calculate_average([1.5, 2.5, 3.0, 3.5]) == pytest.approx(2.625)



def test_empty_list():
    with pytest.raises(ValueError):
        calculate_average([])
