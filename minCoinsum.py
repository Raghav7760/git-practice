import math

def coinChange(coins,amt):
    ans = solve(coins,len(coins),amt)
    if(ans == math.inf):
        return -1
    return ans


def solve(coins,n,sum):
    if n == 0:
        return math.inf 
    if sum == 0:
        return 0
    if coins[n-1] > sum:
        return solve(coins,n-1,sum)
    else:
        take = 1+solve(coins,n,sum - coins[n-1])
        skip = solve(coins,n-1,sum)
        return min(take,skip)


print(coinChange([1,4,1,1 ,4],6))