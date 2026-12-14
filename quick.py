import random

# Partition function
def partition(a, low, high):
    pivot = a[high]
    i = low - 1

    for j in range(low, high):
        if a[j] <= pivot:
            i += 1
            a[i], a[j] = a[j], a[i]

    a[i + 1], a[high] = a[high], a[i + 1]
    return i + 1


# Quick Sort function
def quick_sort(a, low, high, randomized=False):
    if low < high:

        if randomized:
            r = random.randint(low, high)
            a[r], a[high] = a[high], a[r]

        p = partition(a, low, high)

        quick_sort(a, low, p - 1, randomized)
        quick_sort(a, p + 1, high, randomized)


# Main program
n = int(input("Enter number of elements: "))
arr = list(map(int, input("Enter elements: ").split()))

a = arr.copy()
b = arr.copy()

quick_sort(a, 0, n - 1)
quick_sort(b, 0, n - 1, True)

print("Deterministic Quick Sort:", *a)
print("Randomized Quick Sort:", *b)
