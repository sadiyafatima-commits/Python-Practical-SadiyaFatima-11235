# Functional Data Pipeline and Recursive Toolkit

total_operations = 0

# Recursive Fibonacci
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n-1) + fibonacci(n-2)

# Recursive Factorial
def factorial(n):
    if n == 0 or n == 1:
        return 1
    return n * factorial(n-1)

# Recursive List Sum
def list_sum(lst):
    if len(lst) == 0:
        return 0
    return lst[0] + list_sum(lst[1:])

# Recursive Binary Search
def binary_search(lst, key, low, high):
    if low > high:
        return -1

    mid = (low + high) // 2

    if lst[mid] == key:
        return mid
    elif key < lst[mid]:
        return binary_search(lst, key, low, mid-1)
    else:
        return binary_search(lst, key, mid+1, high)

# Default and Keyword Arguments
def calculate(a, b=10):
    global total_operations
    total_operations += 1
    return a + b

# Data Transformation Pipeline
def pipeline(numbers):
    clean = list(filter(lambda x: x >= 0, numbers))
    even = list(filter(lambda x: x % 2 == 0, clean))
    discounted = list(map(lambda x: x * 0.9, even))
    squared = list(map(lambda x: x ** 2, even))

    print("Clean Numbers:", clean)
    print("Even Numbers:", even)
    print("Discounted Values:", discounted)
    print("Squared Values:", squared)

# Main Menu
while True:
    print("\n--- FUNCTIONAL TOOLKIT ---")
    print("1. Fibonacci")
    print("2. Factorial")
    print("3. Recursive List Sum")
    print("4. Binary Search")
    print("5. Default and Keyword Arguments")
    print("6. Data Transformation Pipeline")
    print("7. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        n = int(input("Enter number: "))
        print("Fibonacci:", [fibonacci(i) for i in range(n)])

    elif choice == 2:
        n = int(input("Enter number: "))
        print("Factorial:", factorial(n))

    elif choice == 3:
        lst = list(map(int, input("Enter numbers: ").split()))
        print("List Sum:", list_sum(lst))

    elif choice == 4:
        lst = sorted(list(map(int, input("Enter sorted numbers: ").split())))
        key = int(input("Enter number to search: "))
        result = binary_search(lst, key, 0, len(lst)-1)
        print("Found at index:", result)

    elif choice == 5:
        a = int(input("Enter first number: "))
        b = int(input("Enter second number: "))
        print("Default argument result:", calculate(a))
        print("Keyword argument result:", calculate(a, b=b))
        print("Total operations:", total_operations)

    elif choice == 6:
        numbers = list(map(int, input("Enter numbers: ").split()))
        pipeline(numbers)

    elif choice == 7:
        print("Program ended.")
        break

    else:
        print("Invalid choice!")