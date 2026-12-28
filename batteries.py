def batteries(volts, x):

    small = sorted(v for v in volts if v < x)
    phone = len(volts) - len(small) 
    lo , hi = 0 , len(small) - 1
    while lo < hi:
        if small[lo] + small[hi] >= x:
            phone += 1
            lo += 1
            hi -= 1
        else:
            lo += 1
    return print(phone)


batteries([1,2,3,4,5],4)

#You have N batteries, where battery i has a voltage volts[i]. A phone needs at least X volts to be charged.
#
# with one battery whose voltage is at least X, or
# with two batteries whose voltages add up to at least X.
# Each battery can be used only once.
# Return the maximum number of phones that can be charged.
