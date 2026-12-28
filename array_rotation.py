def rotation(nums,k):
    # if not nums:
    # return
    n = len(nums)
    k =k%n
    temp = [0] * n 
    for i in range(n):
        temp[(i+k)%n] = nums[i]
    for j in range(n):
        nums[j] = temp[j]
    return nums
print( rotation([1,2,3,4,5,6,7],3) )

#reversing method for O(n) 

def rotation(nums,k):
    n = len(nums)
    k = k%n

    nums += nums[0:n-1]
    nums += nums[0:k-1]
    nums += nums[k:n-1]
    return nums


rotation([1,2,3,4,5,6],3)