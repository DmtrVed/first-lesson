def power_set(items):
    result = [()]
    for item in items:
        result += [subset + (item,) for subset in result]
    return result