# Gradient Descent Algorithm

f = lambda x: (x + 3) ** 2
df = lambda x: 2 * (x + 3)

x = 2
learning_rate = 0.01
precision = 0.000001
max_iters = 10000

for i in range(max_iters):
    new_x = x - learning_rate * df(x)

    if abs(new_x - x) < precision:
        break

    x = new_x

print("Local Minima:", round(x, 6))
print("Minimum Value:", round(f(x), 6))
print("Iterations:", i + 1)
