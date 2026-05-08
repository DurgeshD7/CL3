import random

# Create random population
population = []

for i in range(5):

    neurons = random.randint(1, 100)
    layers = random.randint(1, 5)

    population.append([neurons, layers])

print("Population:")
print(population)

# Find best individual
best = random.choice(population)

print("Best Parameters:")
print("Neurons =", best[0])
print("Layers =", best[1])
