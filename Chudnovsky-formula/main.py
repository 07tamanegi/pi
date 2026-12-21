from decimal import Decimal, getcontext
from math import factorial

def chudnovsky(digits):
    getcontext().prec = digits + 20

    C = Decimal(426880) * Decimal(10005).sqrt()

    M = 1
    L = 13591409
    X = 1
    K = 6
    S = Decimal(L)

    for i in range(1, digits // 14 + 2):
        M = (M * (K**3 - 16*K)) // (i**3)
        L += 545140134
        X *= -262537412640768000
        S += Decimal(M * L) / X
        K += 12

    pi = C / S

    return pi

digits = 1000

pi = chudnovsky(digits)

print(f"{pi:.{digits}f}")
