"""
utils_12_functions.py
A simple Python file containing 12 example utility functions.
"""

# 1. Add two numbers
def add(a, b):
    return a + b

def add(a,b,c):
    return a+b+c
# 2. Subtract two numbers
def subtract(a, b):
    return a - b


# 3. Multiply two numbers
def multiply(a, b):
    return a * b


# 4. Divide two numbers (safe)
def divide(a, b):
    if b == 0:
        return None
    return a / b


# 5. Check if a number is even
def is_even(n):
    return n % 2 == 0


# 6. Find maximum in a list
def find_max(numbers):
    if not numbers:
        return None
    return max(numbers)


# 7. Find minimum in a list
def find_min(numbers):
    if not numbers:
        return None
    return min(numbers)


# 8. Reverse a string
def reverse_string(text):
    return text[::-1]


# 9. Count vowels in a string
def count_vowels(text):
    vowels = "aeiouAEIOU"
    return sum(1 for ch in text if ch in vowels)


# 10. Calculate factorial
def factorial(n):
    if n < 0:
        return None
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result


# 11. Check if a number is prime
def is_prime(n):
    if n <= 1:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True


# 12. Generate Fibonacci series up to n terms
def fibonacci(n):
    if n <= 0:
        return []
    series = [0, 1]
    while len(series) < n:
        series.append(series[-1] + series[-2])
    return series[:n]
