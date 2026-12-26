def km_to_miles(km):
    return km * 0.621371

def kg_to_pounds(kg):
    return kg * 2.20462

def celsius_to_fahrenheit(c):
    return (c * 9/5) + 32

while True:
    print("\n===== UNIT CONVERTER =====")
    print("1. Kilometers to Miles")
    print("2. Kilograms to Pounds")
    print("3. Celsius to Fahrenheit")
    print("4. Exit")

    choice = input("Enter your choice (1-4): ")

    if choice == "4":
        print("Thank you for using Unit Converter!")
        break

    if choice not in ["1", "2", "3"]:
        print("Invalid choice! Please try again.")
        continue

    try:
        value = float(input("Enter the value: "))

        if choice == "1":
            print(f"Result: {km_to_miles(value):.2f} miles")

        elif choice == "2":
            print(f"Result: {kg_to_pounds(value):.2f} pounds")

        elif choice == "3":
            print(f"Result: {celsius_to_fahrenheit(value):.2f} Fahrenheit")

    except ValueError:
        print("Invalid input! Please enter a number.")