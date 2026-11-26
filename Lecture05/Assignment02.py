#Create a program where the user can enter names continuously until they
# input an empty string. After each entry, the program should either
# display New name or Existing name based on whether the name
# has already been entered. Finally, the program will output all unique names,
# one per line, in any order. Use a set to store the
# names.

names = set()

name = input("Please enter your name: ")

while name != "":
    if name not in names:
        names.add(name)
        print("New name")
    else:
        print("Existing name")
    name = input("Please enter your name: ")
print("All unique names")
for x in names:
    print(x)
