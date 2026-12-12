import math

BACK_INPUTS = {"b", "back"}


def unit_selection():

    while True:

        print("Available Unit Conversions\n")

        print("Categories:\n"
              "1: Length\n"
              "2: Mass/Weight\n"
              "3: Temperature\n"
              "4: Time\n"
              "5: Speed\n"
              "6: Data Storage\n"
              "7: Exit\n")

        category = read_input("Enter the Category you want to select: ")

        if category is None:
            print("Exiting...")
            break

        if category == "7":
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


def length_conversion():

    conversions = {
        "1": {"name": "Kilometres to Metres",
              "from": "km",
              "to": "m",
              "factor": 1000},
        "2": {"name": "Metres to Kilometres",
              "from": "m",
              "to": "km",
              "factor": 0.001},
        "3": {"name": "Metres to Centimetres",
              "from": "m",
              "to": "cm",
              "factor": 100},
        "4": {"name": "Centimetres to Metres",
              "from": "cm",
              "to": "m",
              "factor": 0.01},
        "5": {"name": "Millimetres to Centimetres",
              "from": "mm",
              "to": "cm",
              "factor": 0.1},
        "6": {"name": "Miles to Kilometres",
              "from": "mi",
              "to": "km",
              "factor": 1.609344},
        "7": {"name": "Feet to Metres",
              "from": "ft",
              "to": "m",
              "factor": 0.3048},
        "8": {"name": "Inches to Centimetres",
              "from": "in",
              "to": "cm",
              "factor": 2.54}
    }

    print("You selected Length Unit Converter")

    display_conversion_menu(conversions)
    display_result(conversions)


def mass_conversion():

    conversions = {
        "1": {"name": "Kilograms to Grams",
              "from": "kg",
              "to": "g",
              "factor": 1000},
        "2": {"name": "Grams to Kilograms",
              "from": "g",
              "to": "kg",
              "factor": 0.001},
        "3": {"name": "Milligrams to Grams",
              "from": "mg",
              "to": "g",
              "factor": 0.001},
        "4": {"name": "Grams to Milligrams",
              "from": "g",
              "to": "mg",
              "factor": 1000},
        "5": {"name": "Pounds to Kilograms",
              "from": "lb",
              "to": "kg",
              "factor": 0.45359237},
        "6": {"name": "Ounces to Grams",
              "from": "oz",
              "to": "g",
              "factor": 28.349523125},
        "7": {"name": "Tonnes to Kilograms",
              "from": "t",
              "to": "kg",
              "factor": 1000}
    }

    print("You selected Mass/Weight Unit Converter")

    display_conversion_menu(conversions)
    display_result(conversions)


def temperature_conversion():

    conversions = {
        "1": {"name": "Celsius to Fahrenheit", "from": "°C", "to": "°F"},
        "2": {"name": "Fahrenheit to Celsius", "from": "°F", "to": "°C"},
        "3": {"name": "Celsius to Kelvin", "from": "°C", "to": "K"},
        "4": {"name": "Kelvin to Celsius", "from": "K", "to": "°C"},
        "5": {"name": "Fahrenheit to Kelvin", "from": "°F", "to": "K"},
        "6": {"name": "Kelvin to Fahrenheit", "from": "K", "to": "°F"}
    }

    print("You selected Temperature Unit Converter")

    display_conversion_menu(conversions)
    display_temperature_result(conversions)


def time_conversion():

    conversions = {
        "1": {"name": "Seconds to Minutes",
              "from": "s",
              "to": "min",
              "factor": 1/60},
        "2": {"name": "Minutes to Hours",
              "from": "min",
              "to": "h",
              "factor": 1/60},
        "3": {"name": "Hours to Minutes",
              "from": "h",
              "to": "min",
              "factor": 60},
        "4": {"name": "Hours to Days",
              "from": "h",
              "to": "d",
              "factor": 1/24},
        "5": {"name": "Days to Hours",
              "from": "d",
              "to": "h",
              "factor": 24},
        "6": {"name": "Days to Weeks",
              "from": "d",
              "to": "week", "factor": 1/7},
        "7": {"name": "Weeks to Days",
              "from": "week",
              "to": "d",
              "factor": 7}
    }

    print("You selected Time Unit Converter")

    display_conversion_menu(conversions)
    display_result(conversions)


def speed_conversion():

    conversions = {
        "1": {"name": "Kilometres per Hour to Metres per Second",
              "from": "km/h",
              "to": "m/s",
              "factor": 1/3.6},
        "2": {"name": "Metres per Second to Kilometres per Hour",
              "from": "m/s",
              "to": "km/h",
              "factor": 3.6},
        "3": {"name": "Miles per Hour to Kilometres per Hour",
              "from": "mph",
              "to": "km/h",
              "factor": 1.609344},
        "4": {"name": "Kilometres per Hour to Miles per Hour",
              "from": "km/h",
              "to": "mph",
              "factor": 1/1.609344}
    }

    print("You selected Speed Unit Converter")

    display_conversion_menu(conversions)
    display_result(conversions)


def data_storage_conversion():

    conversions = {
        "1": {"name": "Bytes to Kibibytes",
              "from": "B",
              "to": "KiB",
              "factor": 0.0009765625},
        "2": {"name": "Kibibytes to Bytes",
              "from": "KiB",
              "to": "B",
              "factor": 1024},
        "3": {"name": "Kibibytes to Mebibytes",
              "from": "KiB",
              "to": "MiB",
              "factor": 0.0009765625},
        "4": {"name": "Mebibytes to Kibibytes",
              "from": "MiB",
              "to": "KiB",
              "factor": 1024},
        "5": {"name": "Mebibytes to Gibibytes",
              "from": "MiB",
              "to": "GiB",
              "factor": 0.0009765625},
        "6": {"name": "Gibibytes to Mebibytes",
              "from": "GiB",
              "to": "MiB",
              "factor": 1024},
        "7": {"name": "Gibibytes to Tebibytes",
              "from": "GiB",
              "to": "TiB",
              "factor": 0.0009765625},
        "8": {"name": "Tebibytes to Gibibytes",
              "from": "TiB",
              "to": "GiB",
              "factor": 1024}
    }

    print("You selected Data Storage Unit Converter")

    display_conversion_menu(conversions)
    display_result(conversions)


def display_conversion_menu(conversions):

    print("Available conversions:-")
    for a, b in conversions.items():
        print(f"{a}. {b['name']}")


def perform_conversion(conversions):

    selected_conversion = conversions_selection(conversions)

    if selected_conversion is None:
        return None

    while True:
        value = get_input()

        if value is None:
            return None

        if value < 0:
            print("Invalid Input! Enter positive values only.")
            continue

        break

    result = value * conversions[selected_conversion]["factor"]

    return {
        "value": value,
        "result": result,
        "conversion": conversions[selected_conversion]
    }


def calculate_temperature(value, selection):

    # Validate absolute zero
    if selection in ("1", "3") and value < -273.15:
        print("Invalid Input! Below absolute zero.")
        return None

    elif selection in ("2", "5") and value < -459.67:
        print("Invalid Input! Below absolute zero.")
        return None

    elif selection in ("4", "6") and value < 0:
        print("Invalid Input! Kelvin cannot be below zero.")
        return None

    if selection == "1":
        result = (value * 9/5) + 32

    elif selection == "2":
        result = (value - 32) * 5/9

    elif selection == "3":
        result = value + 273.15

    elif selection == "4":
        result = value - 273.15

    elif selection == "5":
        result = (value - 32) * 5/9 + 273.15

    elif selection == "6":
        result = (value - 273.15) * 9/5 + 32

    else:
        print("Invalid Temperature Conversion.")
        return None

    return result


def conversions_selection(conversions):

    while True:
        selection = read_input(
            "Enter the conversion number ('b' to go back): ")

        if selection is None or selection.lower() in BACK_INPUTS:
            return None

        if selection in conversions:
            print(f"You selected: {conversions[selection]['name']}")
            return selection

        print("Invalid Input! Select from the available conversions")


def get_input(prompt="Enter the value ('b' to go back): "):

    while True:
        unit = read_input(prompt)

        if unit is None or unit.lower() in BACK_INPUTS:
            return None

        try:
            value = float(unit)

            if not math.isfinite(value):
                print("Invalid Input! Enter a finite number.")
                continue

            return value

        except ValueError:
            print("Invalid Input! Enter a number.")


def read_input(prompt):
    try:
        return input(prompt).strip()
    except (EOFError, KeyboardInterrupt):
        print()
        return None


def display_temperature_result(conversions):

    selected_conversion = conversions_selection(conversions)

    if selected_conversion is None:
        return None

    value = get_input()

    if value is None:
        return None

    result = calculate_temperature(value, selected_conversion)

    if result is None:
        return None

    conversion = conversions[selected_conversion]

    print(f"{value:g} {conversion['from']} = "
          f"{result:.2f} {conversion['to']}")

    return result


def display_result(conversions):

    data = perform_conversion(conversions)

    if data is None:
        return None

    value = data["value"]
    result = data["result"]
    conversion = data["conversion"]

    print(f"{value:g} {conversion['from']} = "
          f"{result:g} {conversion['to']}")

    return result


def main():
    unit_selection()


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\nExiting....")
