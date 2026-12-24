# Sum of Digits
num = input("Enter a number: ")
total = 0

for digit in num:
    total = total + int(digit)

print("Sum of digits:", total)

# Reverse of a Number
num = input("Enter a number: ")
rev = num[::-1]

print("Reversed number:", rev)
# Palindrome Number
num = input("Enter a number: ")

if num == num[::-1]:
    print(num, "is a Palindrome!")
else:
    print(num, "is NOT a Palindrome.")

# Product of Digits
num = input("Enter a number: ")
product = 1

for digit in num:
    product = product * int(digit)

print("Product of digits:", product)
# Fibonacci Series
terms = int(input("How many terms do you want? "))

a = 0
b = 1

print("Fibonacci Series:")
for i in range(terms):
    print(a, end=" ")
    next_num = a + b
    a = b
    b = next_num