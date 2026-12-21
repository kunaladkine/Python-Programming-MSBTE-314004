# Function Without Argument
def greet():
    print("Hello World")

#function with argument
def add(a,b):
    print("Addition :",a+b)

#function returning value
def multiply(a,b):
    return  a*b


#calling the function
print("1. Function without arguments")
greet()

print("2. Function with arguments")
add(4,5)

print("3. Function with arguments")
result=multiply(4,5)
print(result)