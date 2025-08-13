from calculator import evaluate


def test_addition():
    assert evaluate("2 + 2") == 4


def test_subtraction():
    assert evaluate("5 - 3") == 2


def test_multiplication():
    assert evaluate("3 * 4") == 12


def test_division():
    assert evaluate("10 / 4") == 2.5


def test_parentheses():
    assert evaluate("2 * (3 + 4)") == 14


def test_power():
    assert evaluate("2 ** 3") == 8
