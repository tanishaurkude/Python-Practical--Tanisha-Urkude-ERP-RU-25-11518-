# Name: Tanisha Urkude
# Roll No: RU-25-11518
# Unit: 2 - Collections, Modules & Functions
# Question: 2.3 - Fault-Tolerant Scientific Calculator & Logger
import math


class NegativeSqrtError(Exception):
    """Raised when square root of a negative number is requested."""


def add(a, b): return a + b
def sub(a, b): return a - b
def mul(a, b): return a * b
def div(a, b): return a / b  # ZeroDivisionError raised naturally
def power(a, b): return math.pow(a, b)  # may raise OverflowError


def sqrt(a):
    if a < 0:
        raise NegativeSqrtError("Cannot take square root of a negative number.")
    return math.sqrt(a)


def log(a): return math.log(a)  # ValueError if a <= 0
def sin(a): return math.sin(math.radians(a))
def cos(a): return math.cos(math.radians(a))
def tan(a): return math.tan(math.radians(a))


BINARY = {"1": ("Add", add), "2": ("Subtract", sub), "3": ("Multiply", mul),
          "4": ("Divide", div), "5": ("Power", power)}
UNARY = {"6": ("Square root", sqrt), "7": ("Natural log", log),
         "8": ("sin (deg)", sin), "9": ("cos (deg)", cos), "10": ("tan (deg)", tan)}

history = []
attempts = 0
failed = 0

while True:
    print("\n--- Scientific Calculator ---")
    for k, (n, _) in {**BINARY, **UNARY}.items():
        print(f"{k:>2}. {n}")
    print(" H. History    0. Exit")
    choice = input("Choice: ").strip().upper()
    if choice == "0":
        break
    if choice == "H":
        if not history:
            print("No history yet.")
        for i, h in enumerate(history, 1):
            print(f"{i}. {h['op']}({h['inputs']}) = {h['result']}")
        continue
    if choice not in BINARY and choice not in UNARY:
        print("Invalid choice.")
        continue

    attempts += 1
    try:
        if choice in BINARY:
            name, fn = BINARY[choice]
            a = float(input("First number: "))
            b = float(input("Second number: "))
            result, inputs = fn(a, b), (a, b)
        else:
            name, fn = UNARY[choice]
            a = float(input("Number: "))
            result, inputs = fn(a), (a,)
    except NegativeSqrtError as e:
        failed += 1
        print("Error:", e)
    except ValueError as e:
        failed += 1
        print("Error: invalid input or domain error ->", e)
    except ZeroDivisionError:
        failed += 1
        print("Error: division by zero is not allowed.")
    except OverflowError:
        failed += 1
        print("Error: result too large.")
    else:
        history.append({"op": name, "inputs": inputs, "result": result})
        print(f"Result: {result}")
    finally:
        print(f"[AUDIT] attempts={attempts} successful={len(history)} failed={failed}")

print("\nFinal history:", len(history), "valid calculation(s). Goodbye!")
