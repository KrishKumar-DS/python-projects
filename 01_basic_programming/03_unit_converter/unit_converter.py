def length_conversion():

    conversions = {
        "1": "Kilometres(km)  ->  Metres(m)",
        "2": "Metres(m)  ->  Kilometres(km)",
        "3": "Metres(m)  ->  Centimetres(cm)",
        "4": "Centimetres(cm)  ->  Metres(m)",
        "5": "Millimetres(mm)  ->  Centimetres(cm)",
        "6": "Miles(mi)  ->  Kilometres(km)",
        "7": "Feet(ft)  ->  Metres(m)",
        "8": "Inches( in )  ->  Centimetres (cm)"
    }

    print("You selected Length Unit Converter")
    print("Available conversions:-")

    for a, b in conversions.items():
        print(f"{a}. {b}")

    while True:
        selection = input("Enter the number: ").strip()

        if selection not in conversions:
            print("Invalid Input! Select from the available conversions")
            continue
        else:
            print(f"You select: {conversions[selection]}")


def mass_conversion():

    conversions = {
        "1": "Kilograms(kg)  ->  Grams(g)",
        "2": "Grams(g)  ->  Kilograms(kg)",
        "3": "Milligrams(mg)  ->  Grams(g)",
        "4": "Grams(g)  ->  Milligrams(mg)",
        "5": "Pounds(lb)  ->  Kilograms(kg)",
        "6": "Ounces(oz)  ->  Grams(g)",
        "7": "Tonnes(t)  ->  Kilograms(kg)"
    }

    print("You select Mass/Weight Unit Converter")
    print("Available conversions:-")

    for a, b in conversions.items():
        print(f"{a}. {b}")

    while True:
        selection = input("Enter the number: ").strip()

        if selection not in conversions:
            print("Invalid Input! Select from the available conversions")
            continue
        else:
            print(f"You select: {conversions[selection]}")


def temperature_conversion():

    conversions = {
        "1": "Celsius(°C)  ->  Fahrenheit(°F)",
        "2": "Fahrenheit(°F)  ->  Celsius(°C)",
        "3": "Celsius(°C)  ->  Kelvin(K)",
        "4": "Kelvin(K)  ->  Celsius(°C)",
        "5": "Fahrenheit(°F)  ->  Kelvin(K)",
        "6": "Kelvin(K)  ->  Fahrenheit(°F)"
    }

    print("You select Temperature Unit Converter")
    print("Available conversions:-")

    for a, b in conversions.items():
        print(f"{a}. {b}")

    while True:
        selection = input("Enter the number: ").strip()

        if selection not in conversions:
            print("Invalid Input! Select from the available conversions")
            continue
        else:
            print(f"You select: {conversions[selection]}")


def time_conversion():

    conversions = {
        "1": "Seconds  ->  Minutes",
        "2": "Minutes  ->  Hours",
        "3": "Hours  ->  Minutes",
        "4": "Hours  ->  Days",
        "5": "Days  ->  Hours",
        "6": "Days  ->  Weeks",
        "7": "Weeks  ->  Days"
    }

    print("You select Time Unit Converter")
    print("Available conversions:-")

    for a, b in conversions.items():
        print(f"{a}. {b}")

    while True:
        selection = input("Enter the number: ").strip()

        if selection not in conversions:
            print("Invalid Input! Select from the available conversions")
            continue
        else:
            print(f"You select: {conversions[selection]}")


def speed_conversion():

    conversions = {
        "1": "km/h  ->  m/s",
        "2": "m/s  ->  km/h",
        "3": "mph  ->  km/h",
        "4": "km/h  ->  mph"
    }

    print("You select Speed Unit Converter")
    print("Available conversions:-")

    for a, b in conversions.items():
        print(f"{a}. {b}")

    while True:
        selection = input("Enter the number: ").strip()

        if selection not in conversions:
            print("Invalid Input! Select from the available conversions")
            continue
        else:
            print(f"You select: {conversions[selection]}")


def data_storage_conversion():

    conversions = {
        "1": "Bytes(B)  ->  Kilobytes(KB)",
        "2": "Kilobytes(KB)  ->  Bytes(B)",
        "3": "Kilobytes(KB)  ->  Megabytes(MB)",
        "4": "Megabytes(MB)  ->  Kilobytes(KB)",
        "5": "Megabytes(MB)  ->  Gigabytes(GB)",
        "6": "Gigabytes(GB)  ->  Megabytes(MB)",
        "7": "Gigabytes(GB)  ->  Terabytes(TB)",
        "8": "Terabytes(TB)  ->  Gigabytes(GB)"
    }

    print("You select Data Storage Unit Converter")
    print("Available conversions:-")

    for a, b in conversions.items():
        print(f"{a}. {b}")

    while True:
        selection = input("Enter the number: ").strip()

        if selection not in conversions:
            print("Invalid Input! Select from the available conversions")
            continue
        else:
            print(f"You select: {conversions[selection]}")


def unit_selection():
    print("Category of Unit Conversions")

    print("Category 1: Length\n"
          "Category 2: Mass/Weight\n"
          "Category 3: Temperature\n"
          "Category 4: Time\n"
          "Category 5: Speed\n"
          "Category 6: Data Storage\n")

    while True:
        category = input("Enter the Category you want to select: ").strip()

        if category.lower() == "exit":
            print("Exiting...")
            break

        elif category == "1":
            length_conversion()
        elif category == "2":
            mass_conversion()
        elif category == "3":
            temperature_conversion()
        elif category == "4":
            time_conversion()
        elif category == "5":
            speed_conversion()
        elif category == "6":
            data_storage_conversion()
        else:
            print("Invalid Input! Try Again, Enter the number of category.")
            continue


def get_input():

    while True:
        unit = input("Enter the unit: ").strip()
        if unit.isdigit():
            return unit
        else:
            print("Invalid Input! try Again")
            continue


def display_result():
    pass


def main():
    pass


if __name__ == "__main__":
    main()
