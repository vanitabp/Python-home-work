def calculate_sum(numbers):
    total = 0

    for num in numbers:
        total = total + num

    return total

my_list = [15, 20, 25, 30, 35]

result = calculate_sum(my_list)

print("Sum of all numbers:", result)