# Unit Converter

A Python-based command-line application that converts values between different units of measurement.

The project focuses on practicing Python fundamentals, particularly functions, dictionaries, loops, conditional statements, mathematical operations, input validation, and exception handling.

## Features

- **Multiple Conversion Categories:** Supports six categories: Length, Mass/Weight, Temperature, Time, Speed, and Data Storage.
- **Length Conversion:** Converts between kilometres, metres, centimetres, millimetres, miles, feet, and inches.
- **Mass/Weight Conversion:** Converts between kilograms, grams, milligrams, pounds, ounces, and tonnes.
- **Temperature Conversion:** Converts between Celsius, Fahrenheit, and Kelvin using dedicated mathematical formulas.
- **Time Conversion:** Converts between seconds, minutes, hours, days, and weeks.
- **Speed Conversion:** Converts between kilometres per hour, metres per second, and miles per hour.
- **Data Storage Conversion:** Converts between bytes, kibibytes, mebibytes, gibibytes, and tebibytes using binary conversion factors (1024).
- **Input Validation:** Rejects invalid numeric inputs and non-finite values such as `nan` and `inf`.
- **Navigation:** Allows users to return to the previous menu by entering `b` or `back`.
- **Exit Handling:** Allows users to exit through the main menu or keyboard interruption.

## Technologies Used

- **Language:** Python 3.12+
- **Libraries:** Python Standard Library (`math`)
- **Interface:** Command-Line Interface (CLI)

## Project Structure

```text
03_unit_converter/
├── unit_converter.py
└── README.md
```

## How to Run

1. Clone the repository:

   ```bash
   git clone https://github.com/KrishKumar-DS/python-projects.git
   ```

2. Navigate to the project directory:

   ```bash
   cd python-projects/01_basic_programming/03_unit_converter
   ```

3. Run the program:

   ```bash
   python3 unit_converter.py
   ```

## Available Conversion Categories

| Category     | Available Conversions                                                 |
| ------------ | --------------------------------------------------------------------- |
| Length       | Kilometres, metres, centimetres, millimetres, miles, feet, and inches |
| Mass/Weight  | Kilograms, grams, milligrams, pounds, ounces, and tonnes              |
| Temperature  | Celsius, Fahrenheit, and Kelvin                                       |
| Time         | Seconds, minutes, hours, days, and weeks                              |
| Speed        | Kilometres per hour, metres per second, and miles per hour            |
| Data Storage | Bytes, Kibibytes, Mebibytes, Gibibytes, and Tebibytes                 |

**Total: 40 conversion options across 6 categories.**

## Example Execution

```text
Available Unit Conversions

Categories:
1: Length
2: Mass/Weight
3: Temperature
4: Time
5: Speed
6: Data Storage
7: Exit

Enter the Category you want to select: 1

You selected Length Unit Converter

Available conversions:-
1. Kilometres to Metres
2. Metres to Kilometres
3. Metres to Centimetres
4. Centimetres to Metres
5. Millimetres to Centimetres
6. Miles to Kilometres
7. Feet to Metres
8. Inches to Centimetres

Enter the conversion number ('b' to go back): 1

You selected: Kilometres to Metres

Enter the value ('b' to go back): 5

5 km = 5000 m
```

## Python Concepts Practiced

- **Functions:** Creating reusable functions for individual conversion categories and operations.
- **Conditional Statements:** Using `if`, `elif`, and `else` to handle menu selection and conversion logic.
- **Loops:** Using `while` loops to keep the application running and re-prompt users when input is invalid.
- **Dictionaries:** Storing conversion names, source units, target units, and conversion factors in structured dictionaries.
- **Mathematical Operations:** Applying multiplication and mathematical formulas to convert measurements.
- **Type Conversion:** Converting user input into floating-point numbers using `float()`.
- **Exception Handling:** Using `try` and `except` to handle invalid numeric input and keyboard interruptions.
- **Input Validation:** Checking numeric inputs, rejecting non-finite values, and validating temperature limits.
- **Code Reusability:** Using shared functions for conversion selection, input handling, and result display.
- **Program Structure:** Separating conversion categories, calculation logic, and display logic into individual functions.

## Error Handling

The program handles:

- Non-numeric input such as `abc` or an empty line: displays an error message and re-prompts.
- Non-finite numeric values such as `nan`, `inf`, and `-inf`: rejects the input.
- Invalid category selection: displays an error message and re-prompts.
- Invalid conversion selection: asks the user to select an available conversion.
- Negative input values for ordinary unit conversions: rejected by the current uploaded implementation.
- Temperature values below absolute zero: rejected with an explanatory message.
- `b` or `back`: returns the user to the previous menu.
- `Ctrl+C` or `Ctrl+D`: handles keyboard interruption or end-of-input and exits the application.

## Learning Outcomes

Through this project, I practiced how to:

1. Organize multiple conversion operations into separate functions.
2. Store and retrieve structured information using dictionaries.
3. Apply mathematical formulas to solve practical conversion problems.
4. Build menu-driven command-line applications.
5. Validate user input and handle exceptions.
6. Reuse common functions across multiple conversion categories.
7. Separate conversion calculations from user interaction and output.

## Future Improvements

- Add more conversion categories and unit options.
- Allow users to perform multiple conversions without repeatedly navigating menus.
- Add reverse conversion functionality.
- Improve numerical precision and result formatting.
- Add automated unit tests for conversion formulas and input validation.
- Separate conversion data, calculation logic, and command-line interface into different modules.
- Add a graphical user interface (GUI) or web interface.

---

**Project Status:** V1 In Progress

**Part of:** [Python Projects](https://github.com/KrishKumar-DS/python-projects)
