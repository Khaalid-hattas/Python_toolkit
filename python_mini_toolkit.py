import math
import random
import os


def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')


# -----------------------------
# Calculator
# -----------------------------
def calculator():
    print("\n=== Calculator ===")

    try:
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
                print("Cannot divide by zero!")
                return
            result = num1 / num2
        else:
            print("Invalid operator!")
            return

        print(f"Result: {result}")

    except ValueError:
        print("Invalid input! Please enter numbers only.")


# -----------------------------
# Number Guessing Game
# -----------------------------
def guessing_game():
    print("\n=== Number Guessing Game ===")

    secret_number = random.randint(1, 100)
    attempts = 0

    while True:
        try:
            guess = int(input("Guess a number between 1 and 100: "))
            attempts += 1

            if guess < secret_number:
                print("Too low!")
            elif guess > secret_number:
                print("Too high!")
            else:
                print(f"Correct! You guessed it in {attempts} attempts.")
                break

        except ValueError:
            print("Please enter a valid number.")


# -----------------------------
# Password Generator
# -----------------------------
def password_generator():
    print("\n=== Password Generator ===")

    characters = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890!@#$%^&*()"

    try:
        length = int(input("Enter password length: "))

        password = ""  # FIXED ERROR HERE
        for _ in range(length):
            password += random.choice(characters)

        print(f"Generated Password: {password}")

    except ValueError:
        print("Please enter a valid number.")


# -----------------------------
# BMI Calculator
# -----------------------------
def bmi_calculator():
    print("\n=== BMI Calculator ===")

    try:
        weight = float(input("Enter your weight in kg: "))
        height = float(input("Enter your height in meters: "))

        bmi = weight / (height ** 2)

        print(f"Your BMI is: {bmi:.2f}")

        if bmi < 18.5:
            print("Category: Underweight")
        elif bmi < 25:
            print("Category: Normal weight")
        elif bmi < 30:
            print("Category: Overweight")
        else:
            print("Category: Obese")

    except ValueError:
        print("Invalid input! Please enter numbers.")


# -----------------------------
# Main Menu
# -----------------------------
def main_menu():
    while True:
        print("\n================================")
        print("   INTERACTIVE PYTHON TOOLKIT")
        print("================================")
        print("1. Calculator")
        print("2. Number Guessing Game")
        print("3. Password Generator")
        print("4. BMI Calculator")
        print("5. Clear Screen")
        print("6. Exit")

        choice = input("\nChoose an option: ")

        if choice == "1":
            calculator()

        elif choice == "2":
            guessing_game()

        elif choice == "3":
            password_generator()

        elif choice == "4":
            bmi_calculator()

        elif choice == "5":
            clear_screen()

        elif choice == "6":
            print("Goodbye!")
            break

        else:
            print("Invalid choice! Please try again.")


# RUN PROGRAM
main_menu()