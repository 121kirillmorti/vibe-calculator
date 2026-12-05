import pytest

from calculator import calculate


@pytest.mark.parametrize('expr,expected', [
    ('1+1', 2),
    ('2*3+4', 10),
    ('2+3*4', 14),
    ('(2+3)*4', 20),
    ('10/4', 2.5),
    ('7//2', 3),
    ('7%2', 1),
    ('2**10', 1024),
    ('-5+3', -2),
    ('2**3**2', 512),
    ('1.5*2', 3),
])
def test_calculate(expr, expected):
    assert calculate(expr) == pytest.approx(expected)


def test_division_by_zero():
    with pytest.raises(ZeroDivisionError):
        calculate('1/0')


def test_bad_input():
    with pytest.raises(ValueError):
        calculate('1+*2')
