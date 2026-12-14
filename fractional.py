# Input number of items
n = int(input("Enter number of items: "))

items = []

# Input weight and profit
for i in range(n):
    weight, profit = map(int, input("Enter weight and profit: ").split())
    items.append((weight, profit, profit / weight))

# Input knapsack capacity
capacity = int(input("Enter knapsack capacity: "))

# Sort items by profit/weight ratio
items.sort(key=lambda item: item[2], reverse=True)

total_profit = 0

# Select items
for weight, profit, ratio in items:

    if capacity == 0:
        break

    if weight <= capacity:
        total_profit += profit
        capacity -= weight

    else:
        total_profit += ratio * capacity
        capacity = 0

print("Maximum Profit:", total_profit)
