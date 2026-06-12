def removeDuplicates(nums: list[int]) -> int:
    # Edge case: If the array is empty, return 0
    if not nums:
        return 0
    
    # The 'slow' pointer tracks where the next unique element goes
    slow = 1
    
    # The 'fast' pointer scans through the array starting from the second element
    for fast in range(1, len(nums)):
        # If we find a value that is different from the one before it...
        if nums[fast] != nums[fast - 1]:
            # ...we bring it forward to the 'slow' pointer's position
            nums[slow] = nums[fast]
            # Advance the slow pointer
            slow += 1
            
    # 'slow' now represents the count of unique elements
    return slow