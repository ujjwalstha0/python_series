# Scope and Closure in Python

# Scope
# Local scope
def my_function():
    x = 5
    print(x)

my_function()  # Output: 5

# Global scope
y = 10

def my_function2():
    print(y)

my_function2()  # Output: 10

# Nonlocal scope
def outer():
    z = 20

    def inner():
        nonlocal z
        z = 30

    inner()
    print(z)

outer()  # Output: 30

# Closure
def make_multiplier(n):
    def multiplier(x):
        return x * n
    return multiplier

double = make_multiplier(2)
print(double(5))  # Output: 10