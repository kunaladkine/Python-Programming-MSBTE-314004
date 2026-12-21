
# Python Program to Perform Set Operations

# Creating two sets
set1 = {10, 20, 30, 40, 50}
set2 = {30, 40, 50, 60, 70}

print("First Set:", set1)
print("Second Set:", set2)

# 1. Union
print("\nUnion:", set1.union(set2))

# 2. Intersection
print("Intersection:", set1.intersection(set2))

# 3. Difference
print("Difference (Set1 - Set2):", set1.difference(set2))

# 4. Symmetric Difference
print("Symmetric Difference:", set1.symmetric_difference(set2))
