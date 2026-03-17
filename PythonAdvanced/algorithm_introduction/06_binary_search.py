def binary_search(numbers, tgt):
    left = 0
    right = len(numbers) - 1

    while left <= right:
        mid_idx = (left + right) // 2

        mid_el= numbers[mid_idx]
        if mid_el == tgt:
            return mid_idx
        elif mid_el < tgt:
            left = mid_idx + 1
        else:
            right = mid_idx - 1
    return -1


nums = [int(x) for x in input().split()]
target = int(input())
print(binary_search(nums, target))