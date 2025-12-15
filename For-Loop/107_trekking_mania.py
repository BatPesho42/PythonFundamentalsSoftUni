number_groups = int(input())

musala = 0
montblanc = 0
kilimanjaro = 0
k2 = 0
everest = 0

for _ in range(number_groups):
    people_in_group = int(input())

    if people_in_group <= 5:
        musala += people_in_group

    elif 6<= people_in_group <= 12:
        montblanc += people_in_group

    elif 13 <= people_in_group <= 25:
        kilimanjaro += people_in_group

    elif 26 <= people_in_group <= 40:
        k2 += people_in_group

    else:
        everest += people_in_group

total_count = musala + montblanc + kilimanjaro + k2 + everest

perc_musala = musala / total_count * 100
perc_montblanc = montblanc / total_count * 100
perc_kilimanjaro = kilimanjaro / total_count * 100
perc_k2 = k2 / total_count * 100
perc_everest = everest / total_count * 100

print(f"{perc_musala:.2f}%")
print(f"{perc_montblanc:.2f}%")
print(f"{perc_kilimanjaro:.2f}%")
print(f"{perc_k2:.2f}%")
print(f"{perc_everest:.2f}%")