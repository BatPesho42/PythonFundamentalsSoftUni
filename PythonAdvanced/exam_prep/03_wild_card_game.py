def draw_cards(*args, **kwargs):
    monster_cards = []
    spell_cards = []
    if args:
        for card in args:
            if card[1] == "monster":
                monster_cards.append(card[0])
            elif card[1] == "spell":
                spell_cards.append(card[0])

    if kwargs:
        for card, card_type in kwargs.items():
            if card_type == "monster":
                monster_cards.append(card)
            elif card_type == "spell":
                spell_cards.append(card)

    final_string = ""

    if monster_cards:
        sorted_monster_cards = sorted(monster_cards, reverse=True)
        final_string += "Monster cards:\n"
        for card in sorted_monster_cards:
            final_string += f"  ***{card}\n"

    if spell_cards:
        sorted_spell_cards = sorted(spell_cards)
        final_string += "Spell cards:"
        for card in sorted_spell_cards:
            final_string += f"\n  $$${card}"

    return final_string

print(draw_cards(("cyber dragon", "monster"), freeze="spell",))
print(draw_cards(("celtic guardian", "monster"), ("earthquake", "spell"), ("fireball", "spell"), raigeki="spell", destroy="spell",))
print(draw_cards(("brave attack", "spell"), ("freeze", "spell"), lightning_bolt="spell", fireball="spell",))
