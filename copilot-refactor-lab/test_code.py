"""Unit tests for the public functions defined in main.py."""

import pytest

import main


@pytest.mark.parametrize(
    ("items", "expected"),
    [
        ([], []),
        ([1], [1]),
        ([1, 2, 3], [1, 2, 3]),
        ([3, 2, 1], [1, 2, 3]),
        ([4, 1, 3, 1, 2], [1, 1, 2, 3, 4]),
    ],
)
def test_bubble_sort_orders_values(items, expected):
    assert main.bubble_sort(items) == expected


def test_bubble_sort_accepts_iterables_and_does_not_mutate_input():
    items = [3, 1, 2]

    result = main.bubble_sort(iter(items))

    assert result == [1, 2, 3]
    assert result is not items
    assert items == [3, 1, 2]


@pytest.mark.parametrize(
    ("numbers", "expected"),
    [
        ([], 0),
        ([1, 2, 3], 14),
        ([-2, 3], 13),
        ([1.5, 2.0], 6.25),
    ],
)
def test_sum_of_squares(numbers, expected):
    assert main.sum_of_squares(numbers) == pytest.approx(expected)


def test_sum_of_squares_accepts_iterables():
    assert main.sum_of_squares(number for number in [1, 2, 3]) == 14
