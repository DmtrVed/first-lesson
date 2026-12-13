def _shift(ch, k, sign):
    base = ord('A') if ch.isupper() else ord('a')
    return chr((ord(ch) - base + sign * k) % 26 + base)


def vigenere_encrypt(text, key):
    key = key.lower()
    result = []
    j = 0
    for ch in text:
        if ch.isalpha():
            k = ord(key[j % len(key)]) - ord('a')
            result.append(_shift(ch, k, 1))
            j += 1
        else:
            result.append(ch)
    return "".join(result)


def vigenere_decrypt(text, key):
    key = key.lower()
    result = []
    j = 0
    for ch in text:
        if ch.isalpha():
            k = ord(key[j % len(key)]) - ord('a')
            result.append(_shift(ch, k, -1))
            j += 1
        else:
            result.append(ch)
    return "".join(result)