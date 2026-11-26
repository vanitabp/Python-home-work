def print_restaurant(name, address):
    print(f"Name: {name}")
    print(f"Address: {address}")
    print("--------------------------------------------")


restaurants = [
    ("Ravintola Ragu", "Ludviginkatu 3-5, 00130 Helsinki"),
    ("La Galleria", "Unioninkatu 30, 00100 Helsinki"),
    ("Ravintola Nokka", "Kanavaranta 7 F, 00160 Helsinki"),
    ("Lappi Ravintola", "Annankatu 22, 00100 Helsinki"),
    ("Restaurant Bona Fide", "Vironkatu 8, 00170 Helsinki"),
]


print("--------------------------------------------")
for name, address in restaurants:
    print_restaurant(name, address)




