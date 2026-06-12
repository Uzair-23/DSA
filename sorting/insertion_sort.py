def insertion_sort(arr: list[int]) -> list[int]:
    # Start from the second element (index 1) up to the end
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        
        # Move elements of arr[0..i-1] that are greater than the key
        # to one position ahead of their current position
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]  # Shift element to the right
            j -= 1
            
        # Insert the key into its correct, cleared slot
        arr[j + 1] = key
        
    return arr