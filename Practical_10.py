#Creating a Set
#collection of unique values
#we cant do indexing in set

# we can create a set using culry braces

my_set = {10,20,30,40,50}

print("Original Set : ", my_set)

# Access
for item in my_set:
    print(item)

# Update Set Values
my_set.add(60)
print("After adding Value :", my_set)

# Update Multiple Values / elements
my_set.update([70,80,90])
print("Multiple Values AFter : ",my_set)

#delete an element
my_set.remove(60)
print(my_set)

del my_set

my_set={10,20}
print(my_set)
