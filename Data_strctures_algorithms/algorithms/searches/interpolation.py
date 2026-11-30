
def interpolation(ar, x):
    low = 0
    high = len(ar) - 1

    while low <= high and ar[low] <= x <= ar[high]:
        if ar[high] == ar[low]:
            return low if ar[low] == x else None

        # guess where x should be, assuming values are spread evenly
        pos = low + (x - ar[low]) * (high - low) // (ar[high] - ar[low])

        if ar[pos] == x:
            return pos
        elif ar[pos] < x:
            low = pos + 1
        else:
            high = pos - 1

    return None


ar = [1, 3, 4, 5, 5, 6, 7, 10, 12, 15]
# x=6
#lo=0, high=9
# pos = 0 + (6-1)*(9)//14
# pos = 45//14 = 3

# low = 1, high=9
# pos = 1+(6-3)*8//12
# pos=1+2=3

# low = 2, high=9
# pos = 2+4*7/11
# pos = 4


print(interpolation(ar, 1))   # 0
print(interpolation(ar, 7))   # 6
print(interpolation(ar, 15))  # 9
print(interpolation(ar, 8))   # None
print(interpolation([], 3))   # None
