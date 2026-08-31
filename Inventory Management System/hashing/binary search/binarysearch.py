# Binary Search in Python

def binary_search(arr, target):
    low = 0
    high = len(arr) - 1

    # Continue searching while the range is valid
    while low <= high:

        # Find the middle element
        mid = (low + high) // 2

        # If target is found
        if arr[mid] == target:
            return mid

        # If target is greater, search the right half
        elif arr[mid] < target:
            low = mid + 1

        # If target is smaller, search the left half
        else:
            high = mid - 1

    # Target not found
    return -1


# Sorted array
arr = [10, 20, 30, 40, 50, 60, 70]

# Element to search
target = 50

# Call binary search
result = binary_search(arr, target)

# Display result
if result != -1:
    print("Element found at index:", result)
else:
    print("Element not found")