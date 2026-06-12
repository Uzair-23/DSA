def binary(lst,target):
    left=0
    right=len(lst)-1
    
    while left <= right:
        # Find the middle point
        mid = (left + right) // 2
        
        # Case 1: Target found
        if lst[mid] == target:
            return mid
        
        # Case 2: Target is smaller than mid, eliminate the right half
        elif lst[mid] > target:
            right = mid - 1
            
        # Case 3: Target is larger than mid, eliminate the left half
        else:
            left = mid + 1
            
    return -1  # Target not found

lst=[2,4,6,8,10]

print(binary(lst,10))
