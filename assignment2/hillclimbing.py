import random
from itertools import combinations

WEIGHTS = {
    (1, 4): 4,
    (2, 8): 4,
    (3, 4): 1,
    (3, 5): 5,
    (3, 6): 1,
    (3, 7): 3,
    (3, 8): 3,
    (4, 7): 1,
    (4, 8): 1,
    (5, 7): 1,
    (6, 7): 5,
}


def fitness(placement):
    interference = 0

    for (p1, p2), weight in WEIGHTS.items():
        # Spots 1-4 use channel 6.
        # Spots 5-8 use channel 11.
        ch1 = 6 if placement[p1 - 1] <= 4 else 11
        ch2 = 6 if placement[p2 - 1] <= 4 else 11

        if ch1 == ch2:
            interference += weight

    return 28 - interference


def hill_climbing(start):
    current = start.copy()

    while True:
        current_fitness = fitness(current)
        best_fitness = current_fitness
        best_neighbor = None

        # Examine all 28 possible swaps
        for i, j in combinations(range(8), 2):
            neighbor = current.copy()
            neighbor[i], neighbor[j] = (
                neighbor[j], neighbor[i]
            )

            score = fitness(neighbor)

            if score > best_fitness:
                best_fitness = score
                best_neighbor = neighbor

        # No strictly improving neighbor
        if best_neighbor is None:
            return current_fitness

        current = best_neighbor


results = []

for run in range(1, 51):
    rng = random.Random(run)

    start = list(range(1, 9))
    rng.shuffle(start)

    final_fitness = hill_climbing(start)
    results.append(final_fitness)

    print(f"{run:2d} | {final_fitness}")


best = max(results)
successes = results.count(best)

print("\nBest fitness:", best)
print("Runs reaching best:", successes)
print("Mean final fitness:", sum(results) / len(results))
