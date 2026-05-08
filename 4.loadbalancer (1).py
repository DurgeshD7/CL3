import random

servers = ["A", "B", "C"]

index = 0

for i in range(5):

    # Round Robin
    rr = servers[index]
    index = (index + 1) % len(servers)

    # Random
    rand = random.choice(servers)

    print("Request", i + 1)
    print("Round Robin:", rr)
    print("Random:", rand)
    print()
