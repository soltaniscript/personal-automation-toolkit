
def calculator():
    print("\n--- Calculator ---")

    num1 = float(input("Enter first number: "))
    operator = input("Enter operator (+, -, *, /): ")
    num2 = float(input("Enter second number: "))

    if operator == "+":
        result = num1 + num2

    elif operator == "-":
        result = num1 - num2

    elif operator == "*":
        result = num1 * num2

    elif operator == "/":
        if num2 == 0:
            print("Error: Cannot divide by zero.")
            return
        result = num1 / num2

    else:
        print("Invalid operator.")
        return

    print("Result:", result)


def temperature_converter():
    print("\n--- Temperature Converter ---")

    print("1. Celsius to Fahrenheit")
    print("2. Fahrenheit to Celsius")

    choice = input("Choose conversion: ")

    if choice == "1":
        celsius = float(input("Enter temperature in Celsius: "))
        fahrenheit = (celsius * 9 / 5) + 32
        print("Temperature in Fahrenheit:", fahrenheit)

    elif choice == "2":
        fahrenheit = float(input("Enter temperature in Fahrenheit: "))
        celsius = (fahrenheit - 32) * 5 / 9
        print("Temperature in Celsius:", celsius)

    else:
        print("Invalid choice.")


def text_analyzer():
    print("\n--- Text Analyzer ---")

    text = input("Enter your text: ")

    total_characters = len(text)

    words = text.split()
    word_count = len(words)

    characters_without_spaces = len(text.replace(" ", ""))

    sentences = text.count(".") + text.count("!") + text.count("?")

    uppercase_text = text.upper()

    print("\n--- Analysis Result ---")
    print("Total characters:", total_characters)
    print("Word count:", word_count)
    print("Characters without spaces:", characters_without_spaces)
    print("Sentence count:", sentences)
    print("Uppercase text:", uppercase_text)


def show_menu():
    print("\n===== Personal Automation Toolkit =====")
    print("1. Calculator")
    print("2. Temperature Converter")
    print("3. Text Analyzer")
    print("0. Exit")


def main():
    while True:
        show_menu()

        choice = input("Choose a tool: ")

        if choice == "1":
            calculator()

        elif choice == "2":
            temperature_converter()

        elif choice == "3":
            text_analyzer()

        elif choice == "0":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()
