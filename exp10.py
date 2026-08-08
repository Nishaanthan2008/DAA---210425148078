import random
import time
import sys

sys.setrecursionlimit(20000)

comparisons = 0


def partition(arr, low, high):

    global comparisons

    pivot = arr[high]

    i = low - 1

    for j in range(low, high):

        comparisons += 1

        if arr[j] <= pivot:

            i += 1

            arr[i], arr[j] = arr[j], arr[i]

    arr[i + 1], arr[high] = arr[high], arr[i + 1]

    return i + 1


def deterministic_quicksort(arr, low, high):

    if low < high:

        pivot_index = partition(arr, low, high)

        deterministic_quicksort(
            arr,
            low,
            pivot_index - 1
        )

        deterministic_quicksort(
            arr,
            pivot_index + 1,
            high
        )


def randomized_quicksort(arr, low, high):

    if low < high:

        random_index = random.randint(low, high)

        arr[random_index], arr[high] = (
            arr[high],
            arr[random_index]
        )

        pivot_index = partition(arr, low, high)

        randomized_quicksort(
            arr,
            low,
            pivot_index - 1
        )

        randomized_quicksort(
            arr,
            pivot_index + 1,
            high
        )


def run_test(sort_function, original_array):

    global comparisons

    arr = original_array[:]

    comparisons = 0

    start = time.perf_counter()

    sort_function(arr, 0, len(arr) - 1)

    end = time.perf_counter()

    execution_time = (end - start) * 1000

    return comparisons, execution_time


# Array size

N = 5000


test_cases = {

    "Random":
        [random.randint(1, 100000) for _ in range(N)],

    "Sorted":
        list(range(N)),

    "Reverse":
        list(range(N, 0, -1)),

    "Nearly Sorted":
        list(range(N))
}


# Make nearly sorted array slightly shuffled

nearly_sorted = test_cases["Nearly Sorted"]

for _ in range(N // 20):

    i = random.randint(0, N - 1)
    j = random.randint(0, N - 1)

    nearly_sorted[i], nearly_sorted[j] = (
        nearly_sorted[j],
        nearly_sorted[i]
    )


print(
    f"{'Input Type':<18}"
    f"{'DQS Comps':>12}"
    f"{'DQS Time(ms)':>15}"
    f"{'RQS Comps':>12}"
    f"{'RQS Time(ms)':>15}"
)

print("-" * 72)


for case, array in test_cases.items():

    d_comps, d_time = run_test(
        deterministic_quicksort,
        array
    )

    r_comps, r_time = run_test(
        randomized_quicksort,
        array
    )

    print(
        f"{case:<18}"
        f"{d_comps:>12}"
        f"{d_time:>15.2f}"
        f"{r_comps:>12}"
        f"{r_time:>15.2f}"
    )