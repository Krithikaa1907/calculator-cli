
import math
import re
from datetime import datetime

# ─────────────────────────────────────────
#  ANSI Colors (no library needed!)
# ─────────────────────────────────────────
GREEN  = "\033[92m"
CYAN   = "\033[96m"
YELLOW = "\033[93m"
RED    = "\033[91m"
BOLD   = "\033[1m"
RESET  = "\033[0m"

history = []

# ─────────────────────────────────────────
#  BASIC OPERATIONS
# ─────────────────────────────────────────
def add(a, b):        return a + b
def subtract(a, b):   return a - b
def multiply(a, b):   return a * b
def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero!")
    return a / b

# ─────────────────────────────────────────
#  SCIENTIFIC OPERATIONS
# ─────────────────────────────────────────
def square_root(a):
    if a < 0:
        raise ValueError("Cannot find square root of negative number!")
    return math.sqrt(a)

def power(a, b):      return math.pow(a, b)
def percentage(a, b): return (a / 100) * b  # b% of a
def log_base(a):
    if a <= 0:
        raise ValueError("Log undefined for zero or negative!")
    return math.log10(a)

# ─────────────────────────────────────────
#  EXPRESSION MODE (e.g. 3 + 5 * 2)
# ─────────────────────────────────────────
def safe_eval(expression):
    allowed = re.fullmatch(r"[\d\s\+\-\*\/\.\(\)]+", expression)
    if not allowed:
        raise ValueError("Invalid expression! Only use numbers and + - * / ( )")
    result = eval(expression)
    return result

# ─────────────────────────────────────────
#  HISTORY
# ─────────────────────────────────────────
def save_to_history(entry):
    timestamp = datetime.now().strftime("%H:%M:%S")
    history.append(f"[{timestamp}]  {entry}")

def show_history():
    print(f"\n{CYAN}{BOLD}{'─'*40}")
    print("       📜 Calculation History")
    print(f"{'─'*40}{RESET}")
    if not history:
        print(f"{YELLOW}  No calculations yet!{RESET}")
    else:
        for i, item in enumerate(history, 1):
            print(f"{GREEN}  {i}. {item}{RESET}")
    print(f"{CYAN}{'─'*40}{RESET}")

def export_history():
    if not history:
        print(f"{YELLOW}  Nothing to export yet!{RESET}")
        return
    with open("calc_history.txt", "w") as f:
        f.write("=== Calculator History ===\n\n")
        for item in history:
            f.write(item + "\n")
    print(f"{GREEN}  ✅ History saved to calc_history.txt{RESET}")

# ─────────────────────────────────────────
#  DISPLAY MENU
# ─────────────────────────────────────────
def show_menu():
    print(f"""
{CYAN}{BOLD}╔══════════════════════════════════════╗
║       🧮  SMART CALCULATOR CLI       ║
╠══════════════════════════════════════╣
║  BASIC           SCIENTIFIC          ║
║  1. Addition     5. Square Root      ║
║  2. Subtraction  6. Power (a^b)      ║
║  3. Multiply     7. Percentage       ║
║  4. Divide       8. Log (base 10)    ║
╠══════════════════════════════════════╣
║  9.  Expression Mode  (3+5*2)        ║
║  10. View History                    ║
║  11. Export History to File          ║
║  0.  Exit                            ║
╚══════════════════════════════════════╝{RESET}""")

# ─────────────────────────────────────────
#  MAIN
# ─────────────────────────────────────────
def calculator():
    print(f"{BOLD}{GREEN}\n  Welcome to Smart Calculator CLI! 🚀{RESET}")

    while True:
        show_menu()
        choice = input(f"{YELLOW}  Enter choice: {RESET}").strip()

        if choice == '0':
            print(f"\n{GREEN}{BOLD}  Thanks for using Smart Calculator! Bye 👋{RESET}\n")
            break

        elif choice == '10':
            show_history()
            continue

        elif choice == '11':
            export_history()
            continue

        elif choice == '9':
            expr = input(f"{YELLOW}  Enter expression (e.g. 3 + 5 * 2): {RESET}").strip()
            try:
                result = safe_eval(expr)
                print(f"{GREEN}  ✅ Result: {expr} = {result}{RESET}")
                save_to_history(f"{expr} = {result}")
            except Exception as e:
                print(f"{RED}  ❌ Error: {e}{RESET}")
            continue

        elif choice in ['5', '8']:
            try:
                a = float(input(f"{YELLOW}  Enter number: {RESET}"))
                if choice == '5':
                    result = square_root(a)
                    label = f"sqrt({a})"
                else:
                    result = log_base(a)
                    label = f"log10({a})"
                print(f"{GREEN}  ✅ Result: {label} = {result:.4f}{RESET}")
                save_to_history(f"{label} = {result:.4f}")
            except Exception as e:
                print(f"{RED}  ❌ Error: {e}{RESET}")
            continue

        elif choice in ['1','2','3','4','6','7']:
            try:
                a = float(input(f"{YELLOW}  Enter first number : {RESET}"))
                b = float(input(f"{YELLOW}  Enter second number: {RESET}"))

                if   choice == '1': result, op = add(a, b),        f"{a} + {b}"
                elif choice == '2': result, op = subtract(a, b),   f"{a} - {b}"
                elif choice == '3': result, op = multiply(a, b),   f"{a} x {b}"
                elif choice == '4': result, op = divide(a, b),     f"{a} / {b}"
                elif choice == '6': result, op = power(a, b),      f"{a} ^ {b}"
                elif choice == '7': result, op = percentage(a, b), f"{b}% of {a}"

                print(f"{GREEN}  ✅ Result: {op} = {result}{RESET}")
                save_to_history(f"{op} = {result}")

            except ValueError as e:
                print(f"{RED}  ❌ Error: {e}{RESET}")
            except Exception:
                print(f"{RED}  ❌ Invalid input! Enter numbers only.{RESET}")

        else:
            print(f"{RED}  ❌ Invalid choice! Enter 0-11.{RESET}")

if __name__ == "__main__":
    calculator()
