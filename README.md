
# Bill Splitter

A simple Python command-line application that calculates
and splits restaurant bills among multiple people.

## Features

- Accepts a custom bill amount.
- Supports multiple people.
- Calculates 16% sales tax.
- Adds a 10% tip after sales tax.
- Splits the final bill equally.
- Rounds financial amounts to two decimal places.
- Displays any rounding difference (missing paisa).
- Uses Python Decimal for accurate financial calculations.
- Handles invalid inputs.

## Technologies

- Python 3
- Decimal module
- Git and GitHub

## How to Run

1. Clone this repository.
2. Open the project folder.
3. Run the application:

   python bill_splitter.py

4. Enter your bill amount and number of people.

## Example

Input:

- Bill: Rs 1000
- People: 3

Calculation:

- Sales Tax (16%): Rs 160
- Bill After Tax: Rs 1160
- Tip (10%): Rs 116
- Final Bill: Rs 1276

Each person's rounded share is Rs 425.33.

Rounding difference: Rs 0.01.

## Learning Objectives

This project demonstrates:

- Python arithmetic operators
- Floating-point calculations
- Decimal precision
- Rounding
- User input and validation
- Functions
- Exception handling

## Author

Muntaha Shahab
S2023065020

## License

This project is available for educational purposes.
