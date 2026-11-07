def count_odd_pentafib(n):
    seq = [0, 1, 1, 2, 4]
    while len(seq) <= n:
        seq.append(sum(seq[-5:]))
    return len({x for x in seq[:n + 1] if x % 2 == 1})