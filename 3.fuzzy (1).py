
import numpy as np

A = np.array([0.2, 0.4, 0.6])
B = np.array([0.3, 0.5, 0.7])

# Union
print("Union:", np.maximum(A, B))

# Intersection
print("Intersection:", np.minimum(A, B))

# Complement
print("Complement of A:", 1 - A)

# Difference
print("Difference:", np.maximum(A - B, 0))

# Cartesian Product
cart = []

for i in A:
    row = []
    for j in B:
        row.append(min(i, j))
    cart.append(row)

cart = np.array(cart)

print("Cartesian Product:")
print(cart)

# Max-Min Composition
result = []

for row in cart:
    temp = []

    for i in range(len(B)):
        temp.append(min(row[i], B[i]))

    result.append(max(temp))

print("Max-Min Composition:")
print(np.array(result))

