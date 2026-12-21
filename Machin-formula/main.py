from decimal import Decimal, getcontext

def arctan(x, precision):
    getcontext().prec = precision + 10

    x = Decimal(x)
    x2 = x * x

    term = x
    result = x
    k = 1

    while True:
        term *= -x2
        add = term / (2 * k + 1)

        if abs(add) < Decimal(10) ** (-(precision + 5)):
            break

        result += add
        k += 1

    return result


def machin(digits):
    getcontext().prec = digits + 10

    pi = (
        16 * arctan(Decimal(1) / 5, digits)
        - 4 * arctan(Decimal(1) / 239, digits)
    )

    return +pi

digits = 1000

pi = machin(digits)

print(f"{pi:.{digits}f}")
