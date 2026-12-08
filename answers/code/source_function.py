def source_function(k, n):
    i = k // n
    j = k % n
    x = i / (n-1)
    y = j / (n-1)
    if 0.1 <= x <= 0.3 and 0.1 <= y <= 0.3:
        return 1.
    return 0.
