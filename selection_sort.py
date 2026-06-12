# Selection Sort Implementation
# Week 8 Assignment

def selection_sort(arr):
    """
    Sorts a list in ascending order using Selection Sort.
    """

    n = len(arr)

    # Move through each position in the array
    for i in range(n):

        # Assume current position contains the smallest value
        min_index = i

        # Find the smallest element in the unsorted portion
        for j in range(i + 1, n):
            if arr[j] < arr[min_index]:
                min_index = j

        # Swap the smallest element with the current position
        arr[i], arr[min_index] = arr[min_index], arr[i]

    return arr


# -------------------------
# Test Cases
# -------------------------

# Random array
test1 = [64, 25, 12, 22, 11]

# Already sorted array
test2 = [1, 2, 3, 4, 5]

# Descending order array
test3 = [5, 4, 3, 2, 1]

# All elements the same
test4 = [7, 7, 7, 7, 7]

# Empty array
test5 = []

# Single element array
test6 = [10]

tests = [test1, test2, test3, test4, test5, test6]

for i, test in enumerate(tests, start=1):
    original = test.copy()
    result = selection_sort(test.copy())

    print(f"Test Case {i}")
    print("Original:", original)
    print("Sorted:  ", result)
    print("-" * 30)