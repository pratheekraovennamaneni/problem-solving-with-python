# basic calculator
 
def add(x, y):
    return x + y

def subtract(x, y):
    return x - y

def multiply(x, y):
    return x * y

def divide(x, y):
    if y == 0:
        return "Error: Division by zero is not allowed."
    return x / y

print(add(12, 20))
print(subtract(20, 12))
print(multiply(12, 20))
print(divide(20, 12))

# grade calculator
c = int(input("Enter your marks: "))
if(c>=90):
    print("Grade A")
elif(c>=80):
    print("Grade B")
elif(c>=70):
    print("Grade C")
elif(c>=60):
    print("Grade D")
else:
    print("Grade F")

# even or odd number
n = int(input("Enter a number: "))
if(n%2==0):
    print("Even number")
else:
    print("Odd number")

# multiplication table
num = int(input("Enter a number to print its multiplication table: "))
for i in range(1, 11):
    print(num, 'x', i, '=', num*i)

# sum of n numbers 
n = int(input("Enter a number: "))
def sum_of_n_numbers(n):
  if n <= 0:
    return 0
  else:
    return (n * (n + 1)) // 2


print("Sum:", sum_of_n_numbers(n))
    
