number_of_lines = int(input())
open_bracket = False
is_balanced = True

for _ in range(number_of_lines):
    input_symbol = input()

    if input_symbol == '(':
        if open_bracket == True:
            is_balanced = False
            break
        open_bracket = True
    elif input_symbol == ')':
        if open_bracket == False:
            is_balanced = False
            break
        elif open_bracket == True:
            is_balanced = True
            open_bracket = False

if is_balanced == True and open_bracket == False:
    print("BALANCED")
else:
    print("UNBALANCED")