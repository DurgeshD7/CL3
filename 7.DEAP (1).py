import random

# Create random population
population = []

for i in range(5):

    individual = []

    for j in range(3):
        individual.append(random.randint(-5, 5))

    population.append(individual)

print("Population:")
print(population)

# Find fitness
best = population[0]
best_fitness = sum(x*x for x in best)

for ind in population:

    fitness = sum(x*x for x in ind)

    if fitness < best_fitness:
        best = ind
        best_fitness = fitness

print("Best Individual:", best)
print("Best Fitness:", best_fitness)
