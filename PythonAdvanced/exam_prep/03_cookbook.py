def cookbook(*args):
    recipes = {}

    for recipe, cuisine, ingredients in args:
        if cuisine not in recipes:
            recipes[cuisine] = {}
        recipes[cuisine][recipe] = ingredients

    final_string = ""

    sorted_recipes = sorted(recipes.items(), key=lambda x: (-len(x[1]), x[0]))
    for cuisine, details in sorted_recipes:
        final_string += f"{cuisine} cuisine contains {len(details)} recipes:\n"
        for dish, ingredients in sorted(details.items(), key=lambda x: x[0]):
            final_string += f"  * {dish} -> Ingredients: {', '.join(ingredients)}\n"

    return final_string.strip()


print(cookbook(
    ("Spaghetti Bolognese", "Italian", ["spaghetti", "tomato sauce", "ground beef"]),
    ("Margherita Pizza", "Italian", ["pizza dough", "tomato sauce", "mozzarella"]),
    ("Tiramisu", "Italian", ["ladyfingers", "mascarpone", "coffee"]),
    ("Croissant", "French", ["flour", "butter", "yeast"]),
    ("Ratatouille", "French", ["eggplant", "zucchini", "tomatoes"])
))
print(cookbook(
    ("Pad Thai", "Thai", ["rice noodles", "shrimp", "peanuts", "bean sprouts", "tamarind sauce"])
))
print(cookbook(
    ("Spaghetti Bolognese", "Italian", ["spaghetti", "tomato sauce", "ground beef"]),
    ("Margherita Pizza", "Italian", ["pizza dough", "tomato sauce", "mozzarella"]),
    ("Tiramisu", "Italian", ["ladyfingers", "mascarpone", "coffee"]),
    ("Croissant", "French", ["flour", "butter", "yeast"]),
    ("Ratatouille", "French", ["eggplant", "zucchini", "tomatoes"]),
    ("Sushi Rolls", "Japanese", ["rice", "nori", "fish", "vegetables"]),
    ("Miso Soup", "Japanese", ["tofu", "seaweed", "green onions"]),
    ("Guacamole", "Mexican", ["avocado", "tomato", "onion", "lime"])
))
