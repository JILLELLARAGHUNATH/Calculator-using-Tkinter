# Calculator using Tkinter

A simple desktop calculator built with Python's built-in Tkinter GUI toolkit. It provides a button-based interface for entering arithmetic expressions.

## Features

- Graphical calculator window.
- Addition, subtraction, multiplication, and division.
- Parentheses and decimal input.
- Modulo operation using the `%` key.
- Clear button and result display.
- Restricted arithmetic evaluator: it does not use Python's `eval()`.
- Input length, expression complexity, exponent, and result-size limits.

## Requirements

- Python 3
- Tkinter (included with many standard Python installations; on some Linux distributions it must be installed separately)

No third-party Python packages are required.

## Run locally

1. Clone the repository:

   ```bash
   git clone https://github.com/JILLELLARAGHUNATH/Calculator-using-Tkinter.git
   ```

2. Open the project directory:

   ```bash
   cd Calculator-using-Tkinter
   ```

3. Run the application:

   ```bash
   python Calculator.py
   ```

A desktop window should open. On Linux, if Tkinter is missing, install the Python Tk package provided by your distribution.

## Run tests

Run the automated evaluator tests from the project directory:

```bash
python -m unittest -v
```

The tests cover arithmetic behavior, operator precedence, parentheses, invalid expressions, division by zero, and rejection of Python code execution.

## Project structure

```text
Calculator-using-Tkinter/
├── Calculator.py
├── test_calculator.py
└── README.md
```

## Security note

The calculator parses expressions with Python's `ast` module and explicitly evaluates only numeric constants and approved arithmetic operators. It rejects names, function calls, attribute access, and other Python syntax rather than executing them. Expression length, syntax-tree size, exponent magnitude, and result magnitude are also limited.

This is a small learning project, not a general-purpose or production-grade calculation service.

## License

No license file is currently included. Add a license before allowing others to reuse or redistribute the code.
