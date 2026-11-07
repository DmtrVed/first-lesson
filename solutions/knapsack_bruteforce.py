def knapsack_bruteforce(items, capacity):
    best = 0
    n = len(items)

    def rec(i, weight, value):
        nonlocal best
        if weight > capacity:
            return
        if i == n:
            if value > best:
                best = value
            return
        rec(i + 1, weight, value)
        rec(i + 1, weight + items[i][0], value + items[i][1])

    rec(0, 0, 0)
    return best