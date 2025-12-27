def binary_search(arr, item):
    """Perform binary search on a sorted array to find the index of the given item.

    Args:
        arr (list): A sorted list of elements to search.
        item: The element to search for in the list.

    Returns:
        int: The index of the item if found; otherwise, -1.
    """
    low = 0
    high = len(arr) - 1

    while low <= high:
        mid = (low + high) // 2
        guess = arr[mid]

        if guess == item:
            return mid
        if guess > item:
            high = mid - 1
        else:
            low = mid + 1

    return None


# Example usage:
if __name__ == "__main__":
    my_list = [1, 3, 5, 7, 9]

    print(binary_search(my_list, 3))  # Output: 1
    print(binary_search(my_list, -1))  # Output: None
