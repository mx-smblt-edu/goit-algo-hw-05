def build_shift_table(pattern):
    table = {}
    length = len(pattern)
    for index, char in enumerate(pattern[:-1]):
        table[char] = length - index - 1
    table.setdefault(pattern[-1], length)
    return table


def boyer_moore_search(text, substring):
    shift_table = build_shift_table(substring)
    i = 0

    while i <= len(text) - len(substring):
        j = len(substring) - 1  # Починаємо з кінця підрядка
        while j >= 0 and text[i + j] == substring[j]:
            j -= 1
        if j < 0:
            return i
        i += shift_table.get(text[i + len(substring) - 1], len(substring))
    return -1
