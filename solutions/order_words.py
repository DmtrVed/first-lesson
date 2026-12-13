def order_words(text):
    if not text:
        return ""
    words = text.split()

    def digit(word):
        for ch in word:
            if ch.isdigit():
                return int(ch)
        return 0

    words.sort(key=digit)
    return " ".join(words)