words = input().split()
palindrome = input()
palindromes = [word for word in words if word == word[::-1]]
#
# for word in words:
#     if word == word[::-1]:
#         palindromes.append(word)

print(palindromes)
print(f"Found palindrome {palindromes.count(palindrome)} times")