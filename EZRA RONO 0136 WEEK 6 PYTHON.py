import random

# Create array of 20 integers between 1 and 100
numbers = [random.randint(1, 100) for _ in range(20)]

# Separate odd and even numbers
odd_numbers = []
even_numbers = []

for num in numbers:
    if num % 2 == 0:
        even_numbers.append(num)
    else:
        odd_numbers.append(num)

print("Original Array:", numbers)
print("Even Numbers:", even_numbers)
print("Odd Numbers:", odd_numbers)