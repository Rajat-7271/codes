# Non-recursive Fibonacci
def fibonacci(n):
    a, b = 0, 1

    print("Non-Recursive Fibonacci Series:")
    for i in range(n):
        print(a, end=" ")
        c = a + b
        a = b
        b = c

    print()


# Recursive Fibonacci
def recursive(n):
    if n <= 1:
        return n

    return recursive(n - 1) + recursive(n - 2)


# Main program
n = int(input("Enter number of terms: "))

fibonacci(n)

print("Recursive Fibonacci Series:")
for i in range(n):
    print(recursive(i), end=" ")
