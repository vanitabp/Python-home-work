# Develop a program to fetch and store airport data. The program will offer three options:
#
# 1. Enter a new airport.
# 2. Fetch information of an existing airport.
# 3. Quit the program.
#
# When entering a new airport, the program will prompt the user for
# the ICAO code and the airport name. When fetching information,
# the program will ask for the ICAO code and return the corresponding airport name.
# The program will continue running until the user chooses to quit.
# Use a dictionary where the ICAO code is the key and the airport name is the value.#

airport = {}

while True:
    option = input("Choose 1 (Add), 2 (Search), 3 (Quit): ")
    if option == "1":
        code = input("Enter ICAO code: ")
        name = input("Enter airport name: ")

        airport[code] = name
        print("Airport saved!")

    elif option == "2":
        code = input("Enter ICAO code: ")

        print(airport.get(code, "Airport not found"))

    elif option == "3":
        print("Goodbye!")
        break

    else:
        print("Invalid choice")

