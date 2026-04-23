# Task 3 - Functional Programming

# 1. Normal function
def greet(name):
    return f"Hello, {name}!"
print(greet("Sasikumar"))

# 2. *args example
def add_numbers(*args):
    return sum(args)
print("Sum:", add_numbers(1, 2, 3, 4))

# 3. **kwargs example
def show_details(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")
print("\nDetails:")
show_details(name="Sasi", age=21, course="Python")        

# 4. Lambda function
square = lambda x: x * x
print("\nSquare of 6:", square(6))

# 5. map() with lambda
numbers = [1, 2, 3, 4, 5]
squares = list(map(lambda x: x*x, numbers))
print("\nSquares List:", squares)

# 6. filter() with lambda
evens = list(filter(lambda x: x % 2 == 0, numbers))
print("Even Numbers:", evens)

# 7. Global vs Local scope
x = 10  # Global variable

def local_scope():
    x = 5  # Local variable
    print("Local x:", x)
local_scope()
print("Global x before:", x)    

def global_scope():
    global x
    x = 20
global_scope()
print("Global x after:", x)        
  