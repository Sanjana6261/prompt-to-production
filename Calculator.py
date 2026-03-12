import sys

def add(x, y):
    """Adds two numbers"""
    return x + y

def subtract(x, y):
    """Subtracts two numbers"""
    return x - y

def multiply(x, y):
    """Multiplies two numbers"""
    return x * y

def divide(x, y):
    """Divides two numbers"""
    if y == 0:
        raise ValueError("Cannot divide by zero!")
    return x / y

def main():
    print("--- Simple Python Calculator ---")
    print("Select operation:")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")

    while True:
        choice = input("\nEnter choice(1/2/3/4) or 'q' to quit: ")
        
        if choice.lower() == 'q':
            print("Exiting calculator...")
            break
            
        if choice in ('1', '2', '3', '4'):
            try:
                num1 = float(input("Enter first number: "))
                num2 = float(input("Enter second number: "))
            except ValueError:
                print("Invalid input! Please enter valid numbers.")
                continue

            if choice == '1':
                print(f"Result: {num1} + {num2} = {add(num1, num2)}")
            elif choice == '2':
                print(f"Result: {num1} - {num2} = {subtract(num1, num2)}")
            elif choice == '3':
                print(f"Result: {num1} * {num2} = {multiply(num1, num2)}")
            elif choice == '4':
                try:
                    print(f"Result: {num1} / {num2} = {divide(num1, num2)}")
                except ValueError as e:
                    print(f"Error: {e}")
        else:
            print("Invalid Input! Please select a valid operation.")

if __name__ == "__main__":
    main()