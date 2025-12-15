countries = input().split(", ")
capitals = input().split(", ")

final_dictionary = {country: capital for (country, capital) in zip(countries, capitals)}

# final_dictionary = {countries[index]: capitals[index] for index in range(len(countries))}

# final_dictionary = dict(zip(countries, capitals))
for key, value in final_dictionary.items():
    print(f"{key} -> {value}")