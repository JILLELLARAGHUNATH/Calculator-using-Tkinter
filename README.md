# Calculator using Tkinter

A simple desktop calculator built with Python's built-in Tkinter GUI toolkit. It provides a button-based interface for entering arithmetic expressions.

## Features

- Graphical calculator window.
- Addition, subtraction, multiplication, and division.
- Parentheses and decimal input.
- Percentage symbol input.
- Clear button and result display.
- Fixed-size desktop window.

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

## Project structure

```text
Calculator-using-Tkinter/
├── Calculator.py
└── README.md
```

## Security note

This project is a learning example. The current implementation evaluates the entered expression using Python's `eval()`. Do not use it with untrusted or externally supplied input. A safer next step is to replace `eval()` with a restricted expression parser (for example, one based on Python's `ast` module) that explicitly permits only numeric constants and approved arithmetic operators.

## License

No license file is currently included. Add a license before allowing others to reuse or redistribute the code.
