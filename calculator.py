def add (a, b):
    return a + b
def subtract (a, b):
    return a - b
def multiply (a, b):
    return a * b
def divide (a, b):
    return a / b
def square (a):
    return a * a
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
print("Select operation:")
print("1. Add")
print("2. Subtract")
print("3. Multiply")
print("4. Divide")
print("5. Square")
choice = input("Enter your choice (1-5): ")
if choice == "1":
    print("Addition:", add(num1, num2))
elif choice == "2":
    print("Subtraction:", subtract(num1, num2))
elif choice == "3":
    print("Multiplication:", multiply(num1, num2))
elif choice == "4":
    if num2 != 0:
        print("Division:", divide(num1, num2))
    else:
        print("Error: Cannot divide by zero!")
elif choice == "5":
    number = float(input("Enter number for square: "))
    print("Square:", square(number))
