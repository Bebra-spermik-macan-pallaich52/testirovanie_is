import pytest

from app.utils.check_str import fix_wrong_result


@pytest.mark.parametrize(
    ("fraction", "expected"),
    [
        ("1/1", "1/1"),
        ("11/10", "10/10"),
        ("9/10", "9/10"),
        ("2147483647/2147483647", "2147483647/2147483647"),
        ('2147483647/2147483646', '2147483646/2147483646'),
        ('1/2147483647', '1/2147483647'),
    ],
)
def test_boundaries(fraction, expected):
    assert fix_wrong_result(fraction) == expected


@pytest.mark.parametrize(
    ("fraction", "expected_message"),
    [
        ("0/1", "Первое число должно быть положительным"),
        ("1/0", "Второе число должно быть положительным"),
        ("2147483648/1", "Число превышает максимальное значение int (2147483647)"),
        ("1/2147483648", "Число превышает максимальное значение int (2147483647)"),
        ("9" * 5000 + "/1", "Число превышает максимальное значение int (2147483647)"),
    ],
)
def test_invalid_boundaries(fraction, expected_message):
    with pytest.raises(ValueError) as error:
        fix_wrong_result(fraction)
    assert str(error.value) == expected_message


def test_positive(positive_case):
    fraction, expected = positive_case
    assert fix_wrong_result(fraction) == expected


def test_negative(negative_case):
    fraction, expected_message = negative_case
    with pytest.raises(ValueError) as error:
        fix_wrong_result(fraction)
    assert str(error.value) == expected_message


def test_random_less_than(random_less_than):
    fraction, expected = random_less_than
    assert fix_wrong_result(fraction) == expected


def test_random_equal(random_equal):
    fraction, expected = random_equal
    assert fix_wrong_result(fraction) == expected


def test_random_greater_than(random_greater_than):
    fraction, expected = random_greater_than
    assert fix_wrong_result(fraction) == expected
