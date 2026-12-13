def is_jumping(n):
    s = str(n)
    for a, b in zip(s, s[1:]):
        if abs(int(a) - int(b)) != 1:
            return False
    return True