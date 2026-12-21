import random

def monte_carlo(n):
    inside = 0

    for _ in range(n):
        x = random.random()
        y = random.random()

        if x*x + y*y <= 1:
            inside += 1

    return 4 * inside / n


print(monte_carlo(1000000))
