
# Program to demonstrate built-in functions/methods on List

# Creating a list
numbers = [50, 20, 40, 10, 30]

print("Original List:", numbers)

# 1. append() - Add an element at the end
numbers.append(60)
print("After append():", numbers)

# 2. extend() - Add multiple elements
numbers.extend([70, 80])
print("After extend():", numbers)

# 3. insert() - Insert element at a specific position
numbers.insert(2, 25)
print("After insert():", numbers)

# 4. remove() - Remove a specified element
numbers.remove(20)
print("After remove():", numbers)

# 5. pop() - Remove the last element
numbers.pop()
print("After pop():", numbers)

# 6. sort() - Sort list in ascending order
numbers.sort()
print("After sort():", numbers)

# 7. reverse() - Reverse the list
numbers.reverse()
print("After reverse():", numbers)

# 8. count() - Count occurrences of an element
numbers.append(50)
print("Count of 50:", numbers.count(50))

print("Final List:", numbers)
