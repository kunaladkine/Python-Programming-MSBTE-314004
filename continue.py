
# Practical No. 6
# Demonstration of Loop Control Statements

print("1. CONTINUE STATEMENT")

for i in range(1, 6):
    if i == 3:
        continue
    print(i)

print("\n2. PASS STATEMENT")

for i in range(1, 6):
    if i == 3:
        pass
    print(i)

print("\n3. BREAK STATEMENT")

for i in range(1, 6):
    if i == 4:
        break
    print(i)

print("\n4. ELSE WITH LOOP")

for i in range(1, 6):
    print(i)
else:
    print("Loop completed successfully!")
