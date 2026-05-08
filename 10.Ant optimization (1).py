import numpy as np
import random

# Distance matrix
distance = np.array([
    [0, 10, 15, 20],
    [10, 0, 35, 25],
    [15, 35, 0, 30],
    [20, 25, 30, 0]
])

num_cities = len(distance)

# Pheromone matrix
pheromone = np.ones((num_cities, num_cities))

# ACO parameters
num_ants = 5
num_iterations = 10
evaporation = 0.5

best_route = None
best_distance = 9999

# ACO Algorithm
for iteration in range(num_iterations):

    all_routes = []

    for ant in range(num_ants):

        visited = []

        current_city = random.randint(0, num_cities - 1)

        visited.append(current_city)

        # Build route
        while len(visited) < num_cities:

            unvisited = []

            for city in range(num_cities):

                if city not in visited:
                    unvisited.append(city)

            # Choose next city using pheromone
            next_city = max(
                unvisited,
                key=lambda city: pheromone[current_city][city]
            )

            visited.append(next_city)

            current_city = next_city

        all_routes.append(visited)

    # Update pheromones
    pheromone = pheromone * (1 - evaporation)

    for route in all_routes:

        total = 0

        for i in range(num_cities - 1):

            a = route[i]
            b = route[i + 1]

            total += distance[a][b]

        # Return to starting city
        total += distance[route[-1]][route[0]]

        # Add pheromone
        for i in range(num_cities - 1):

            a = route[i]
            b = route[i + 1]

            pheromone[a][b] += 1 / total

        # Best route
        if total < best_distance:

            best_distance = total

            best_route = route

# Output
print("Best Route:", best_route)

print("Shortest Distance:", best_distance)
