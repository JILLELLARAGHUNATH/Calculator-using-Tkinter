import ast
import math
import operator
import tkinter as tk


MAX_EXPRESSION_LENGTH = 100
MAX_AST_NODES = 50
MAX_RESULT_MAGNITUDE = 1_000_000_000_000
MAX_EXPONENT_MAGNITUDE = 10

_BINARY_OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Mod: operator.mod,
}
_UNARY_OPERATORS = {
    ast.UAdd: operator.pos,
    ast.USub: operator.neg,
}


def safe_calculate(expression):
    """Evaluate basic arithmetic without executing arbitrary Python code."""
    if not isinstance(expression, str) or not expression.strip():
        raise ValueError("Enter an arithmetic expression.")
    if len(expression) > MAX_EXPRESSION_LENGTH:
        raise ValueError("Expression is too long.")

    try:
        tree = ast.parse(expression, mode="eval")
    except (SyntaxError, ValueError) as exc:
        raise ValueError("Invalid expression.") from exc

    if sum(1 for _ in ast.walk(tree)) > MAX_AST_NODES:
        raise ValueError("Expression is too complex.")

    def evaluate(node):
        if isinstance(node, ast.Expression):
            return evaluate(node.body)

        if isinstance(node, ast.Constant):
            # bool is a subclass of int, so require an exact numeric type.
            if type(node.value) not in (int, float):
                raise ValueError("Only numbers are allowed.")
            return checked(node.value)

        if isinstance(node, ast.BinOp):
            left = evaluate(node.left)
            right = evaluate(node.right)

            if isinstance(node.op, ast.Pow):
                if abs(right) > MAX_EXPONENT_MAGNITUDE:
                    raise ValueError("Exponent is too large.")
                result = operator.pow(left, right)
            else:
                operation = _BINARY_OPERATORS.get(type(node.op))
                if operation is None:
                    raise ValueError("Operator is not allowed.")
                result = operation(left, right)
            return checked(result)

        if isinstance(node, ast.UnaryOp):
            operation = _UNARY_OPERATORS.get(type(node.op))
            if operation is None:
                raise ValueError("Operator is not allowed.")
            return checked(operation(evaluate(node.operand)))

        raise ValueError("Only basic arithmetic is allowed.")

    return evaluate(tree)


def checked(value):
    if type(value) not in (int, float):
        raise ValueError("Invalid result.")
    if not math.isfinite(value) or abs(value) > MAX_RESULT_MAGNITUDE:
        raise ValueError("Result is outside the allowed range.")
    return value


class Calculator:
    def __init__(self, master):
        master.title("Calculator")
        master.geometry("357x420+0+0")
        master.config(bg="gray")
        master.resizable(False, False)

        self.equation = tk.StringVar()
        self.entry_value = ""
        tk.Entry(
            master,
            width=17,
            bg="#fff",
            font=("Arial Bold", 28),
            textvariable=self.equation,
        ).place(x=0, y=0)

        tk.Button(master, width=11, height=4, text="(", relief="flat", bg="white",
                  command=lambda: self.show("(")).place(x=0, y=50)
        tk.Button(master, width=11, height=4, text=")", relief="flat", bg="white",
                  command=lambda: self.show(")")).place(x=90, y=50)
        tk.Button(master, width=11, height=4, text="1", relief="flat", bg="white",
                  command=lambda: self.show(1)).place(x=0, y=125)
        tk.Button(master, width=11, height=4, text="2", relief="flat", bg="white",
                  command=lambda: self.show(2)).place(x=90, y=125)
        tk.Button(master, width=11, height=4, text="3", relief="flat", bg="white",
                  command=lambda: self.show(3)).place(x=180, y=125)
        tk.Button(master, width=11, height=4, text="4", relief="flat", bg="white",
                  command=lambda: self.show(4)).place(x=0, y=200)
        tk.Button(master, width=11, height=4, text="5", relief="flat", bg="white",
                  command=lambda: self.show(5)).place(x=90, y=200)
        tk.Button(master, width=11, height=4, text="6", relief="flat", bg="white",
                  command=lambda: self.show(6)).place(x=180, y=200)
        tk.Button(master, width=11, height=4, text="7", relief="flat", bg="white",
                  command=lambda: self.show(7)).place(x=0, y=275)
        tk.Button(master, width=11, height=4, text="8", relief="flat", bg="white",
                  command=lambda: self.show(8)).place(x=180, y=275)
        tk.Button(master, width=11, height=4, text="9", relief="flat", bg="white",
                  command=lambda: self.show(9)).place(x=90, y=275)
        tk.Button(master, width=11, height=4, text="0", relief="flat", bg="white",
                  command=lambda: self.show(0)).place(x=90, y=350)

        tk.Button(master, width=11, height=4, text="%", relief="flat", bg="white",
                  command=lambda: self.show("%")).place(x=180, y=50)
        tk.Button(master, width=11, height=4, text=".", relief="flat", bg="white",
                  command=lambda: self.show(".")).place(x=180, y=350)
        tk.Button(master, width=11, height=4, text="+", relief="flat", bg="white",
                  command=lambda: self.show("+")).place(x=270, y=275)
        tk.Button(master, width=11, height=4, text="-", relief="flat", bg="white",
                  command=lambda: self.show("-")).place(x=270, y=200)
        tk.Button(master, width=11, height=4, text="/", relief="flat", bg="white",
                  command=lambda: self.show("/")).place(x=270, y=50)
        tk.Button(master, width=11, height=4, text="x", relief="flat", bg="white",
                  command=lambda: self.show("*")).place(x=270, y=125)
        tk.Button(master, width=11, height=4, text="=", relief="flat", bg="white",
                  command=self.solve).place(x=270, y=350)
        tk.Button(master, width=11, height=4, text="C", relief="flat", bg="white",
                  command=self.clear).place(x=0, y=350)

    def show(self, value):
        self.entry_value += str(value)
        self.equation.set(self.entry_value)

    def clear(self):
        self.entry_value = ""
        self.equation.set(self.entry_value)

    def solve(self):
        try:
            result = safe_calculate(self.entry_value)
            self.entry_value = str(result)
            self.equation.set(self.entry_value)
        except (ValueError, ZeroDivisionError, OverflowError):
            self.entry_value = ""
            self.equation.set("Error")


if __name__ == "__main__":
    root = tk.Tk()
    Calculator(root)
    root.mainloop()
