def sliding_window(k,nums):
    max_sum=0
    current_sum=0
    
    # 1. Calculate the sum of the very first window
    for i in range(k):
        current_sum+= nums[i]
    max_sum=current_sum


    # 2. Slide the window over the rest of the array

        # Add the next element entering on the right, 
        # and subtract the element leaving on the left    
    for i in range(k,len(nums)):
        current_sum+=nums[i]-nums[i-k]
        max_sum=max(current_sum,max_sum)
        
    return max_sum
    
nums=[3,1,6,9,4,2]
result=sliding_window(3,nums)
print(result)