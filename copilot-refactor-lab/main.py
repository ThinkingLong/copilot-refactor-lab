"""Small collection of numeric and list utilities."""


def bubble_sort(items):
	"""Sort a sequence or iterable in ascending order.

	Args:
		items: Iterable of comparable values to sort.

	Returns:
		A new list containing the values in ascending order.
	"""
	items = list(items)
	end = len(items) - 1
	while end > 0:
		last_swap = 0
		for index in range(end):
			if items[index] > items[index + 1]:
				items[index], items[index + 1] = items[index + 1], items[index]
				last_swap = index
		end = last_swap
	return items


def sum_of_squares(numbers):
	"""Return the sum of the squares of the supplied numbers.

	Args:
		numbers: Iterable of numeric values to square and sum.

	Returns:
		The sum of each value multiplied by itself.
	"""
	return sum(n * n for n in numbers)

