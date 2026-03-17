def numbers_sums(*args):
    neg_sum = 0
    pos_sum = 0

    for number in args:
        if number < 0:
            neg_sum += number
        else:
            pos_sum += number

    return neg_sum, pos_sum


numbers = [int(num) for num in input().split()]
negative_sum, positive_sum = numbers_sums(*numbers)
print(negative_sum)
print(positive_sum)

if abs(negative_sum) > positive_sum:
    print("The negatives are stronger than the positives")
else:
    print("The positives are stronger than the negatives")