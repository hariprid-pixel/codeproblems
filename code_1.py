# 1. Take two numbers as input and print their sum
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
print("Sum:", a + b)

# 2. Calculate the area of a rectangle
length = float(input("Enter length: "))
width = float(input("Enter width: "))
print("Area of rectangle:", length * width)

# 3. Convert Celsius to Fahrenheit
celsius = float(input("Enter temperature in Celsius: "))
fahrenheit = (celsius * 9/5) + 32
print("Fahrenheit:", fahrenheit)

# 4. Calculate the simple interest
p = float(input("Enter Principal: "))
r = float(input("Enter Rate: "))
t = float(input("Enter Time: "))
si = (p * r * t) / 100
print("Simple Interest:", si)

# 5. Check if a number is positive, negative, or zero
num = int(input("Enter a number: "))
if num > 0:
    print("Positive")
elif num < 0:
    print("Negative")
else:
    print("Zero")

# 6. Find remainder when one number is divided by another
x = int(input("Enter dividend: "))
y = int(input("Enter divisor: "))
print("Remainder:", x % y)

# 7. Swap two variables
a = int(input("Enter a: "))
b = int(input("Enter b: "))
a, b = b, a
print("After swapping: a =", a, "b =", b)

# 8. Check if a number is even or odd
n = int(input("Enter number: "))
if n % 2 == 0:
    print("Even")
else:
    print("Odd")

# 9. Calculate average of three numbers
a = int(input("Enter first: "))
b = int(input("Enter second: "))
c = int(input("Enter third: "))
print("Average:", (a + b + c) / 3)

# 10. Find largest/smallest of two numbers
a = int(input("Enter first: "))
b = int(input("Enter second: "))
print("Largest:", max(a, b))
print("Smallest:", min(a, b))

# 11. Calculate square/cube of a number
n = int(input("Enter number: "))
print("Square:", n**2)
print("Cube:", n**3)

# 12. Find area/circumference of a circle
r = float(input("Enter radius: "))
print("Area:", 3.14159 * r * r)
print("Circumference:", 2 * 3.14159 * r)

# 13. Print ASCII value of a character
ch = input("Enter a character: ")
print("ASCII value:", ord(ch))

# 14. Print first 10 natural numbers
for i in range(1, 11):
    print(i)

# 15. Sum/product of first n natural numbers
n = int(input("Enter n: "))
s = sum(range(1, n+1))
p = 1
for i in range(1, n+1):
    p *= i
print("Sum:", s, "Product:", p)

# 16. Check vowel/consonant
ch = input("Enter a letter: ").lower()
if ch in 'aeiou':
    print("Vowel")
else:
    print("Consonant")

# 17. Check divisibility by 5 and 11
n = int(input("Enter number: "))
if n % 5 == 0 and n % 11 == 0:
    print("Divisible by 5 and 11")
else:
    print("Not divisible by both")

# 18. Check leap year
year = int(input("Enter year: "))
if (year % 400 == 0) or (year % 4 == 0 and year % 100 != 0):
    print("Leap Year")
else:
    print("Not Leap Year")

# 19. Determine grade from marks
marks = int(input("Enter marks: "))
if marks >= 90:
    print("Grade A")
elif marks >= 75:
    print("Grade B")
elif marks >= 50:
    print("Grade C")
else:
    print("Fail")

# 20. Check if a character is alphabet/digit
ch = input("Enter character: ")
if ch.isalpha():
    print("Alphabet")
elif ch.isdigit():
    print("Digit")
else:
    print("Other character")

# 21. Find the day of week (1–7)
day = int(input("Enter number (1–7): "))
days = ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"]
if 1 <= day <= 7:
    print("Day:", days[day-1])
else:
    print("Invalid input")

# 22. Print multiplication table of a number
n = int(input("Enter number: "))
for i in range(1, 11):
    print(n, "x", i, "=", n*i)

# 23. Print numbers from 1 to n / n to 1
n = int(input("Enter n: "))
print("1 to n:")
for i in range(1, n+1):
    print(i, end=" ")
print("\n n to 1:")
for i in range(n, 0, -1):
    print(i, end=" ")

# 24. Print reverse of a string
s = input("Enter string: ")
print("Reverse:", s[::-1])

# 25. Convert to uppercase/lowercase
s = input("Enter string: ")
print("Uppercase:", s.upper())
print("Lowercase:", s.lower())

# 26. Count vowels in a string
s = input("Enter string: ").lower()
count = sum(1 for ch in s if ch in "aeiou")
print("Vowel count:", count)

# 27. Find max/min in array
arr = list(map(int, input("Enter numbers: ").split()))
print("Max:", max(arr))
print("Min:", min(arr))

# 28. Sum/average of array elements
arr = list(map(int, input("Enter numbers: ").split()))
print("Sum:", sum(arr))
print("Average:", sum(arr)/len(arr))

# 29. Reverse an array
arr = list(map(int, input("Enter numbers: ").split()))
print("Reversed:", arr[::-1])

# 30. Sum of all even/odd numbers from 1 to n
n = int(input("Enter n: "))
even_sum = sum(i for i in range(1, n+1) if i % 2 == 0)
odd_sum = sum(i for i in range(1, n+1) if i % 2 != 0)
print("Even Sum:", even_sum, "Odd Sum:", odd_sum)
