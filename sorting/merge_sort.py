def merge_sort(arr):
    """
    Recursively divides the array into smaller halves,
    sorts each half, and then merges them back together.
    """

    # Base case:
    # If the array has 0 or 1 element, it is already sorted.
    if len(arr) <= 1:
        return arr

    # Find the middle index to split the array into two halves.
    mid = len(arr) // 2

    # Recursively sort the left half.
    left_half = merge_sort(arr[:mid])

    # Recursively sort the right half.
    right_half = merge_sort(arr[mid:])

    # Merge the two sorted halves and return the result.
    return merge(left_half, right_half)


def merge(left, right):
    """
    Merges two already-sorted arrays into one sorted array.
    """

    merged = []  # Stores the final merged result

    # Pointers for traversing the left and right arrays
    i = 0  # Pointer for left array
    j = 0  # Pointer for right array

    # Compare elements from both arrays and
    # add the smaller one to the merged array.
    while i < len(left) and j < len(right):

        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1  # Move left pointer forward
        else:
            merged.append(right[j])
            j += 1  # Move right pointer forward

    # If there are remaining elements in the left array,
    # append all of them to the result.
    while i < len(left):
        merged.append(left[i])
        i += 1

    # If there are remaining elements in the right array,
    # append all of them to the result.
    while j < len(right):
        merged.append(right[j])
        j += 1

    return merged


# ---------------- Example ----------------

arr = [38, 27, 43, 3, 9, 82, 10]

print("Original array:", arr)

sorted_arr = merge_sort(arr)

print("Sorted array:", sorted_arr)