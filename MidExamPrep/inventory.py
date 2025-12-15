collected_items = input().split(", ")

while True:
    command = input().split(" - ")

    if command[0] == "Craft!":
        print(", ".join(collected_items))
        break

    item = command[1]
    if command[0] == "Collect":
        if item not in collected_items:
            collected_items.append(item)
    elif command[0] == "Drop":
        if item in collected_items:
            collected_items.remove(item)
    elif command[0] == "Combine Items":
        old_item, new_item = item.split(":")
        if old_item in collected_items:
            for i in range(len(collected_items)):
                if collected_items[i] == old_item:
                    collected_items.insert(i+1, new_item)
    elif command[0] == "Renew":
        if item in collected_items:
            for i in range(len(collected_items)):
                if collected_items[i] == item:
                    collected_items.remove(item)
                    collected_items.append(item)