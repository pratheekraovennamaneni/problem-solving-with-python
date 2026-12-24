# factorial of a number 
def factorial(n):
    if n==0 or n==1:
        return 1
    else:
        return n * factorial(n-1)

print(factorial(int(input("Enter a number to calculate factorial of: "))))

# fibonacci series using recursions
def fibonacci(n):
    if n==0:
        return 0
    if n==1:
        return 1
    return fibonacci(n-1) + fibonacci(n-2)
for i in range(int(input("Enter the number of terms for Fibonacci sequence: "))):
    print(fibonacci(i), end=" ")
# power of digits 
def power(a,n):
    if n==0:
        return 1
    return a * power(a,n-1)
print(power(int(input("first number: ")),int(input("second number: "))))
# sum of digits
def sum_of_digits(n):
    if n==0:
        return 0
    return n % 10 + sum_of_digits(n // 10)
print(sum_of_digits(int(input("Enter a number to calculate sum of digits: "))))
