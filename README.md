# Check-Digit Builder

## Project Description

Check-Digit Builder is an offline Python desktop application that calculates a check digit for a numeric input using different mathematical rules.

It displays the calculation process step by step so users can understand how the final check digit is generated.

## Features

- Enter a numeric input.
- Choose from three check-digit calculation rules.
- Calculate a check digit instantly.
- Display each calculation step.
- Show the final check digit clearly.
- Validate input and display error messages.
- Clear the form and start a new calculation.
- Works completely offline.

## Calculation Rules

1. **Luhn Algorithm** – Uses alternating digit doubling and adjustment to calculate a check digit.
2. **Simple Modulo 10** – Adds all input digits and calculates the check digit using modulo 10.
3. **Alternating Weight Modulo 10** – Multiplies digits by alternating weights of 2 and 1 before calculating the check digit.

## Example

Input number: `12345`

| Rule | Check Digit |
|---|---:|
| Luhn Algorithm | 5 |
| Simple Modulo 10 | 5 |
| Alternating Weight Modulo 10 | 6 |

## Technologies Used

- Python 3
- Tkinter
- Python standard libraries

## Requirements

- Python 3 installed.
- Visual Studio Code or another Python editor.
- No external libraries required.

## How to Run

1. Open the project folder in VS Code.
2. Open Terminal → New Terminal.
3. Run:

```powershell
python main.py
```

4. The Check-Digit Builder window will open.

## How to Use

1. Enter a number containing digits only.
2. Select a calculation rule.
3. Click **Calculate Check Digit**.
4. Review the final check digit.
5. Read the calculation steps.
6. Click **Clear** to perform another calculation.

## Offline Usage

All calculations are performed locally using Python. The application does not require an internet connection, API, or database.

## Note

These are educational check-digit demonstrations. A generated check digit is specific to the selected rule and should not be assumed to be valid for every real-world identification or payment system.