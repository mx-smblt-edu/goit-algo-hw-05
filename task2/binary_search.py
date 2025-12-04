def binary_search(values, value):
    low = 0
    high = len(values) - 1
    count_iterations = 0

    while low <= high:
        count_iterations += 1
        mid = (high + low) // 2

        if values[mid] < value:
            low = mid + 1
        elif values[mid] > value:
            high = mid - 1
        else:
            return count_iterations, values[mid]

    if low < len(values):
        return count_iterations, values[low]
    return count_iterations, None
