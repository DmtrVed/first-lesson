def break_caesar(ciphertext):
    def shift_text(text, shift):
        result = []
        for ch in text:
            if ch.isalpha():
                base = ord('A') if ch.isupper() else ord('a')
                result.append(chr((ord(ch) - base + shift) % 26 + base))
            else:
                result.append(ch)
        return "".join(result)

    common = set("etaoin")
    best_shift = 0
    best_score = -1
    for shift in range(26):
        decoded = shift_text(ciphertext, -shift)
        score = sum(1 for ch in decoded.lower() if ch in common)
        if score > best_score:
            best_score = score
            best_shift = shift
    return shift_text(ciphertext, -best_shift)