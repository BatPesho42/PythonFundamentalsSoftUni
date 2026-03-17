txt = input()

# unique_symbols = set()
#
# for ch in txt:
#     unique_symbols.add(ch)

# for ch in sorted(unique_symbols):
#     print(f"{ch}: {txt.count(ch)} time/s")



# unique_symbols = sorted(set(txt))
#
# for ch in unique_symbols:
#     print(f"{ch}: {txt.count(ch)} time/s")



[print(f"{ch}: {txt.count(ch)} time/s") for ch in sorted(set(txt))]