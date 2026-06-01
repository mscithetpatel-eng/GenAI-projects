def highest(l1, n):
    l1.sort(reverse=True)
    return l1[n-1]

print(highest([1, 5, 7, 8, 3, 4], 3))