
# Practical 3: Demonstration of Operators in Python

a = 10
b = 3

# 1. Arithmetic Operators
print("ARITHMETIC OPERATORS")
print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Division:", a / b)
print("Floor Division:", a // b)
print("Modulus:", a % b)
print("Exponentiation:", a ** b)

# 2. Relational Operators
print("\nRELATIONAL OPERATORS")
print("a > b:", a > b)
print("a < b:", a < b)
print("a == b:", a == b)
print("a != b:", a != b)
print("a >= b:", a >= b)
print("a <= b:", a <= b)

# 3. Logical Operators
print("\nLOGICAL OPERATORS")
print("a > 5 and b < 5:", a > 5 and b < 5)
print("a > 15 or b < 5:", a > 15 or b < 5)
print("not(a > b):", not(a > b))

# 4. Assignment Operators
print("\nASSIGNMENT OPERATORS")
x = 10
print("Initial value:", x)
x += 5
print("After +=:", x)
x -= 2
print("After -=:", x)
x *= 2
print("After *=:", x)
x //= 3
print("After //=:", x)

# 5. Bitwise Operators
print("\nBITWISE OPERATORS")
print("a & b:", a & b)
print("a | b:", a | b)
print("a ^ b:", a ^ b)
print("~a:", ~a)
print("a << 1:", a << 1)
print("a >> 1:", a >> 1)

# 6. Membership Operators
print("\nMEMBERSHIP OPERATORS")
numbers = [10, 20, 30, 40]
print("20 in numbers:", 20 in numbers)
print("50 not in numbers:", 50 not in numbers)

# 7. Identity Operators
print("\nIDENTITY OPERATORS")
p = [1, 2, 3]
q = p
r = [1, 2, 3]
print("p is q:", p is q)
print("p is r:", p is r)
print("p is not r:", p is not r)
