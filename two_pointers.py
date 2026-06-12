def twoSum(numbers: list[int], target: int) -> list[int]:
    # Initialize our two pointers
    left = 0
    right = len(numbers) - 1
    
    # Run the loop until the pointers cross each other
    while left < right:
        current_sum = numbers[left] + numbers[right]
        
        # Case 1: We found the target match
        if current_sum == target:
            return [left + 1, right + 1]  # +1 because the problem uses 1-based indexing
        
        # Case 2: The sum is too small, move left pointer forward to get a larger value
        elif current_sum < target:
            left += 1
            
        # Case 3: The sum is too big, move right pointer backward to get a smaller value
        else:
            right -= 1
            
    return []  # Return empty if no solution is found