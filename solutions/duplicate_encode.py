def duplicate_encode(text):
    otvet = []
    text1 = text.lower()
    for i in range(len(text1)):
        if text1.count(text1[i]) > 1:
            otvet.append(')')
        else:
            otvet.append('(')
    return "".join(otvet)
print(duplicate_encode("Success"))