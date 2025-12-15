def loading_bar(some_number: int) -> str:
    if some_number == 100:
        return "100% Complete!\n[%%%%%%%%%%]"
    load_progress = (some_number // 10) * "%" + (10 - some_number // 10) * "."
    return f"{some_number}% [{load_progress}]\nStill loading..."


number = int(input())
print(loading_bar(number))