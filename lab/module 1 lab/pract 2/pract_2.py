# temperature conversion program
n=int(input("Enter 1 to convert Celsius to Fahrenheit or 2 to convert Fahrenheit to Celsius: "))
if n==1:
    celsius = float(input("Enter temperature in Celsius: "))
    fahrenheit = (celsius * 9/5) + 32
    print(f"{celsius}°C is equal to {fahrenheit}°F")
elif n==2:
    fahrenheit = float(input("Enter temperature in Fahrenheit: "))
    celsius = (fahrenheit - 32) * 5/9
    print(f"{fahrenheit}°F is equal to {celsius}°C")
else:
    print("Invalid input")

# largest of three numbers
a = float(input("Enter first number: "))
b = float(input("Enter second number: "))
c = float(input("Enter third number: "))
if (a >= b) and (a >= c):
    print(a,"is largest")
elif (b>=a)and(b>=c):
    print(b,"b is the largest")
else:
    print(c,"c is the largest")

# simple interest
p = int(input("enter the principle amount :  "))
r = int(input("enter the rate of interest :  "))
t = int(input("enter the time period (in years): "))

def si(p, r, t):
    interest = (p * r * t) / 100
    return interest

result = si(p, r, t)
total_amount=result+p
print("Simple Interest is:", result)
print("total amount is :",total_amount)

# menu driven calculator
def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Error! Division by zero."
    return a / b

while True:
    print("\n--- Simple Calculator ---")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    print("5. Exit")

    choice = input("Enter your choice (1-5): ")

    if choice == '5':
        print("Exiting calculator. Goodbye!")
        break

    if choice in ('1', '2', '3', '4'):
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))

        if choice == '1':
            print("Result:", add(num1, num2))
        elif choice == '2':
            print("Result:", subtract(num1, num2))
        elif choice == '3':
            print("Result:", multiply(num1, num2))
        elif choice == '4':
            print("Result:", divide(num1, num2))
    else:
        print("Invalid choice! Please select a number between 1 and 5.")

