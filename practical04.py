
# Program to demonstrate conditional statements

# 1. if statement
num = 10

if num > 0:
    print("Number is Positive")


# 2. if...else statement
num = 7

if num % 2 == 0:
    print("Number is Even")
else:
    print("Number is Odd")


# 3. if...elif...else statement
marks = 75

if marks >= 80:
    print("Grade A")
elif marks >= 60:
    print("Grade B")
elif marks >= 40:
    print("Grade C")
else:
    print("Fail")


# 4. Nested if statement
age = 22

if age >= 18:
    if age >= 21:
        print("Eligible for voting and driving")
    else:
        print("Eligible for voting")
else:
    print("Not eligible for voting")
