def leibniz(n):
    pi = 0.0

    for k in range(n):
        pi += (-1)**k / (2*k + 1)

    return 4 * pi


print(leibniz(1000000))
