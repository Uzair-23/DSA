def bubble_sort(arr):
    n = len(arr)
    
    # Outer loop tracks how many times we pass through the array
    for i in range(n):
        # Inner loop performs the adjacent comparisons.
        # (The last 'i' elements are already sorted, so we can skip them!)
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                # Swap the elements in-place using Python's clean unpacking syntax
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                
    return arr

arr = [64, 34, 25, 12, 22, 11, 90]
print(bubble_sort(arr))