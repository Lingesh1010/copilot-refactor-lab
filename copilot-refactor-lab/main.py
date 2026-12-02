# Refactored bubble sort for improved efficiency
def bubble_sort(arr):
    """Sort a list in ascending order using bubble sort.

    Args:
        arr: The list of values to sort in place.

    Returns:
        The sorted list.
    """
    n = len(arr)

    for i in range(n):
        swapped = False

        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True

        if not swapped:
            break

    return arr

# Simplified implementation using a generator expression
def sum_of_squares(numbers):
    """Return the sum of the squares of the given numbers.

    Args:
        numbers: An iterable of numbers.

    Returns:
        The sum of each number squared.
    """
    return sum(x ** 2 for x in numbers)