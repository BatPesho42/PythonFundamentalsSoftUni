def plant_garden(available_space, *args, **kwargs):
    plant_types = {k:v for k,v in args}
    requested_plants = {k: v for k, v in sorted(kwargs.items())}

    planted_flowers = {}
    done_planting = False

    for plant, quantity in requested_plants.items():
        if plant in plant_types:
            possible = available_space // plant_types[plant]
            if possible > 0:
                planted_flowers[plant] = int(min(quantity, possible))
                available_space -= planted_flowers[plant] * plant_types[plant]
                if int(min(quantity, possible)) < quantity:
                    done_planting = False
                else:
                    done_planting = True
            else:
                done_planting = False

    final_string = '\n'.join(f'{k}: {v}' for k, v in sorted(planted_flowers.items()))
    if done_planting:
        return f"All plants were planted! Available garden space: {available_space:.1f} sq meters.\nPlanted plants:\n{final_string}"

    else:
        return f"Not enough space to plant all requested plants!\nPlanted plants:\n{final_string}"


# print(plant_garden(50.0, ("rose", 2.5), ("tulip", 1.2), ("sunflower", 3.0), rose=10, tulip=20))
print(plant_garden(20.0, ("rose", 2.0), ("tulip", 1.2), ("sunflower", 3.0), rose=10, tulip=20, sunflower=5))
# print(plant_garden(2.0, ("rose", 2.5), ("tulip", 1.2), ("daisy", 0.2), rose=4, tulip=15, sunflower=3, daisy=4))
# print(plant_garden(50.0, ("tulip", 1.2), ("sunflower", 3.0), rose=10, tulip=20, daisy=1))
