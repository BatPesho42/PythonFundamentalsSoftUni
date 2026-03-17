from collections import deque

substances = list(map(int, input().split(', ')))
crystals = deque(map(int, input().split(', ')))

recipes = {
    110: "Brew of Immortality",
    100: "Essence of Resilience",
    90: "Draught of Wisdom",
    80: "Potion of Agility",
    70: "Elixir of Strength"
}
crafted = []

while substances and crystals:
    current_substance = substances.pop()
    current_crystal = crystals.popleft()
    energy = current_crystal + current_substance
    if energy in recipes and recipes[energy] not in crafted:
        potion = recipes[energy]
        if potion not in crafted:
            crafted.append(potion)

    elif energy >= min(recipes):
        possible = [e for e, p in recipes.items() if e <= energy and p not in crafted]
        if possible:
            potion = recipes[max(possible)]
            crafted.append(potion)
            current_crystal -= 20
            if current_crystal > 0:
                crystals.append(current_crystal)
        else:
            current_crystal -= 5
            if current_crystal > 0:
                crystals.append(current_crystal)

    else:
        current_crystal -= 5
        if current_crystal > 0:
            crystals.append(current_crystal)
    if len(crafted) == 5:
        break

if len(crafted) == 5:
    print("Success! The alchemist has forged all potions!")
else:
    print("The alchemist failed to complete his quest.")

if crafted:
    print(f"Crafted potions: {', '.join(crafted)}")
if substances:
    print(f"Substances: {', '.join(map(str, reversed(substances)))}")
if crystals:
    print(f"Crystals: {', '.join(map(str, crystals))}")
