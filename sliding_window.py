def sliding_window(k,nums):
    max_sum=0
    current_sum=0
    
    for i in range(k):
        current_sum+= nums[i]
    max_sum=current_sum
        
    for i in range(k,len(nums)):
        current_sum+=nums[i]-nums[i-k]
        max_sum=max(current_sum,max_sum)
        
    return max_sum
    
nums=[3,1,6,9,4,2]
result=sliding_window(3,nums)
print(result)