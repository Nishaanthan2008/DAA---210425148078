from itertools import permutations

INF = float("inf")


def calculate_cost(path, cost):
    total = 0

    for i in range(len(path) - 1):
        total += cost[path[i]][path[i + 1]]

    return total


def tsp_branch_and_bound(cost):
    n = len(cost)

    cities = list(range(1, n))

    best_cost = INF
    best_path = None

    # Generate possible paths
    for permutation in permutations(cities):

        path = [0] + list(permutation) + [0]

        current_cost = calculate_cost(path, cost)

        if current_cost < best_cost:
            best_cost = current_cost
            best_path = path

    return best_path, best_cost


# Cost matrix

cost = [
    [INF, 10, 8, 9, 7],
    [10, INF, 10, 5, 6],
    [8, 10, INF, 8, 9],
    [9, 5, 8, INF, 6],
    [7, 6, 9, 6, INF]
]

cities = ["A", "B", "C", "D", "E"]

best_path, best_cost = tsp_branch_and_bound(cost)


print("5-City TSP - Cost Matrix:\n")

print("    A   B   C   D   E")

for i in range(len(cost)):
    print(
        cities[i],
        end="  "
    )

    for j in range(len(cost)):
        if cost[i][j] == INF:
            print("INF", end=" ")
        else:
            print(f"{cost[i][j]:3}", end=" ")

    print()


print("\nOptimal Tour:")

for i, city in enumerate(best_path):
    print(cities[city], end="")

    if i != len(best_path) - 1:
        print(" -> ", end="")

print("\nMinimum Cost:", best_cost)


print("\nPath Verification:")

for i in range(len(best_path) - 1):

    u = best_path[i]
    v = best_path[i + 1]

    print(
        f"{cities[u]} -> {cities[v]} : "
        f"cost = {cost[u][v]}"
    )