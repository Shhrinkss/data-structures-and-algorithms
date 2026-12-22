import pytest

from src.dp_problems import (
    coin_change,
    fibonacci_memo,
    fibonacci_tabulation,
    knapsack_01,
    longest_common_subsequence,
)


def test_fibonacci_both_ways():
    expected = [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
    for n, value in enumerate(expected):
        assert fibonacci_memo(n) == value
        assert fibonacci_tabulation(n) == value
    assert fibonacci_tabulation(50) == 12586269025


def test_fibonacci_negative():
    with pytest.raises(ValueError):
        fibonacci_memo(-1)
    with pytest.raises(ValueError):
        fibonacci_tabulation(-1)


def test_coin_change():
    assert coin_change([1, 2, 5], 11) == 3   # 5 + 5 + 1
    assert coin_change([2], 3) == -1         # cannot be made
    assert coin_change([1, 2, 5], 0) == 0
    assert coin_change([], 5) == -1


def test_longest_common_subsequence():
    assert longest_common_subsequence("abcde", "ace") == 3
    assert longest_common_subsequence("abc", "def") == 0
    assert longest_common_subsequence("", "abc") == 0
    assert longest_common_subsequence("abc", "abc") == 3


def test_knapsack():
    weights = [1, 3, 4, 5]
    values = [1, 4, 5, 7]
    assert knapsack_01(weights, values, 7) == 9   # weights 3 + 4
    assert knapsack_01(weights, values, 0) == 0
    assert knapsack_01([], [], 10) == 0
    with pytest.raises(ValueError):
        knapsack_01([1], [1, 2], 5)
