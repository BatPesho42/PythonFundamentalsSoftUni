def all_the_symbols(first: str, second: str) -> list:
    collected_symbols = []
    for symbol_as_int in range(ord(first) + 1,ord(second)):
        collected_symbols.append(chr(symbol_as_int))
    result = collected_symbols
    return result


first_char = input()
second_char = input()
symbols = all_the_symbols(first_char, second_char)
print(" ".join(symbols))
