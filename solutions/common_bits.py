def has_common_bits(x, y):
    return bin(x & y).count("1") >= 2