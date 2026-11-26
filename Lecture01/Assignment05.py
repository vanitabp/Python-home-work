


talents = int(input("Enter talents: "))
pounds = int(input("Enter pounds: "))
lots = int(input("Enter lots: "))

# Convert everything into grams
total_lots = (talents * 20 * 32) + (pounds * 32) + lots

total_grams = total_lots * 13.3

# Convert grams into kilograms and remaining grams
kilograms = int(total_grams // 1000)
grams = total_grams % 1000

print("The weight in modern units:")
print(kilograms, "kilograms and", round(grams, 2), "grams")
