from math import gcd


def gcd_bit_count(x, y):
    g = gcd(abs(x), abs(y))
    return bin(g).count("1")