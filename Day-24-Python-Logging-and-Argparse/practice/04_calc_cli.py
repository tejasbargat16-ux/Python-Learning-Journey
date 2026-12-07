import argparse


def calculate(a, b, op):
    if op == "add":
        return a + b
    if op == "sub":
        return a - b
    if op == "mul":
        return a * b
    return a / b  # div


parser = argparse.ArgumentParser(description="Simple calculator CLI")
parser.add_argument("a", type=float, help="First number")
parser.add_argument("b", type=float, help="Second number")
parser.add_argument(
    "--op",
    choices=["add", "sub", "mul", "div"],
    default="add",
    help="Operation (default: add)",
)
args = parser.parse_args()

if args.op == "div" and args.b == 0:
    parser.error("Cannot divide by zero")

symbols = {"add": "+", "sub": "-", "mul": "*", "div": "/"}
result = calculate(args.a, args.b, args.op)
print(f"{args.a:g} {symbols[args.op]} {args.b:g} = {result:g}")