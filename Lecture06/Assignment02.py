def gallons_to_litres(gallons):
    litres = gallons * 3.785
    return litres

while True:
    gallons = float(input("Enter gallons (negative value to stop): "))

    if gallons < 0:
        print("Program stopped")
        break

    litres = gallons_to_litres(gallons)
    print(f"{gallons} gallons = {litres:.2f} litres")