history = []


def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        return "Cannot divide by zero"
    return a / b


def show_history():
    if not history:
        print("\n📭 No calculation history.")
        return

    print("\n📜 CALCULATION HISTORY")
    print("-" * 30)

    for calculation in history:
        print(calculation)


print("=" * 40)
print("        🧮 SMART CALCULATOR")
print("=" * 40)

while True:

    print("\n1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Show History")
    print("6. Clear History")
    print("7. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "7":
        print("\n👋 Thanks for using the calculator!")
        break

    if choice == "5":
        show_history()
        continue

    if choice == "6":
        history.clear()
        print("\n🗑️ History cleared!")
        continue

    if choice not in ["1", "2", "3", "4"]:
        print("❌ Invalid choice.")
        continue

    try:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))

        if choice == "1":
            result = add(num1, num2)
            symbol = "+"

        elif choice == "2":
            result = subtract(num1, num2)
            symbol = "-"

        elif choice == "3":
            result = multiply(num1, num2)
            symbol = "*"

        elif choice == "4":
            result = divide(num1, num2)
            symbol = "/"

        calculation = f"{num1} {symbol} {num2} = {result}"

        print("\n✅ Result:", result)

        history.append(calculation)

    except ValueError:
        print("❌ Please enter valid numbers.")