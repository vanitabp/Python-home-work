def remove_uneven(numbers):
    even_numbers = []

    for num in numbers:
        if num % 2 == 0:
            even_numbers.append(num)

    return even_numbers


my_list = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15]
print(remove_uneven(my_list))

new_list = remove_uneven(my_list)

print("Original list:", my_list)
print("List without uneven numbers:", new_list)