def greedy_knapsack(items, capacity):
    sorted_items = sorted(items, key=lambda x: x[1], reverse=True)
    weight = 0
    total = 0
    for w, v in sorted_items:
        if weight + w <= capacity:
            weight += w
            total += v
    return total