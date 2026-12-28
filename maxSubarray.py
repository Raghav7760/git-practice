def maxSubarray(nums):
    curr = 0
    maxSum = nums[0]
    for i in range(len(nums)):
        curr += nums[i]
        maxSum = max(maxSum, curr)
        if(curr < 0):
            curr = 0
              
        
    return maxSum

print(maxSubarray([4,5,3,5,1,3]))
