HISTORY_FILE = "historyfile.txt"


def show_history():
    file = open(HISTORY_FILE, "r")  # read mode
    lines = file.readlines()

    if len(lines) == 0:
        print("No History found!!")
    else:
        for line in reversed(lines):
            print(line.strip())

    file.close()


def clear_history():
    file = open(
        HISTORY_FILE, "w"
    )  # "w - write mode" mode empty's the file for fresh write
    file.close()
    print("History Cleared!!")


def save_to_history(equation, result):
    file = open(HISTORY_FILE, "a")  # append mode
    file.write(equation + "=" + str(result) + "\n")
    file.close()


def calculate(equation):
    # Find which operator is in the equation
    op = None
    for symbol in ("+", "-", "*", "/"):
        if symbol in equation:
            op = symbol
            break

    # if no operator found in the equation, exit
    if op is None:
        print("Invalid input. Use format: num1 + num2 (operators: +, -, *, /)")
        return

    # split by the operator
    parts = equation.split(op)
    if len(parts) != 2:
        print("Invalid equation. Enter two numbers with one operator (e.g. 10 + 5).")
        return

    # extract number as floats from string
    try:
        num1 = float(parts[0].strip())
        num2 = float(parts[1].strip())
    except ValueError:
        print("Invalid numbers. Example: 10 + 5")
        return

    # do the operation
    if op == "+":
        result = num1 + num2
    elif op == "-":
        result = num1 - num2
    elif op == "*":
        result = num1 * num2
    elif op == "/":
        if num2 == 0:
            print("Error: Cannot divide by zero.")
            return
        result = num1 / num2

    if int(result) == result:
        result = int(
            result
        )  # convert float to int if whole number for better readability eg 4.0 -> 4

    print(f"Result: {result}")
    save_to_history(equation, result)


def main():
    print("\n--- Simple Calculator ---")

    while True:
        user_input = input(
            "Enter Operations: + , - , * , /  (or type 'q' to quit, 'c' to clear history, 's' to show history \n"
        )

        if user_input == "q":
            print("Goodbye!!")
            break
        elif user_input == "s":
            show_history()
        elif user_input == "c":
            clear_history()
        else:
            calculate(user_input)


main()
