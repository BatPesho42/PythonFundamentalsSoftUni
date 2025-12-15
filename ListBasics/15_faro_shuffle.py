cards_string = input().split()
number_of_shuffles = int(input())

for current_shuffle in range(number_of_shuffles):
    middle_of_the_deck = len(cards_string) // 2
    left_part = cards_string[:middle_of_the_deck]
    right_part = cards_string[middle_of_the_deck:]
    shuffled_deck = []
    for card in range (len(left_part)):
        shuffled_deck.append(left_part[card])
        shuffled_deck.append(right_part[card])
    cards_string = shuffled_deck.copy()

print(cards_string)