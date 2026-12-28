MOD = 10**9 + 7
def garden(n):

    if n == 1:
        print(1 % MOD)
        return
    if n == 2:
        print(2 % MOD)
        return

    prev2 = 1
    prev1 = 2

    for _ in range(3,n+1) :
        curr = (prev1 + prev2) % MOD
        prev2 = prev1
        prev1 = curr

    print(prev1)


garden(6)