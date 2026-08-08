def first_fit(items, capacity):
    bins = []
    contents = []

    for item in items:

        placed = False

        for i in range(len(bins)):

            if bins[i] >= item:

                bins[i] -= item
                contents[i].append(item)

                placed = True
                break

        if not placed:

            bins.append(capacity - item)
            contents.append([item])

    return contents


def first_fit_decreasing(items, capacity):
    sorted_items = sorted(items, reverse=True)

    return first_fit(sorted_items, capacity)


def best_fit_decreasing(items, capacity):

    sorted_items = sorted(items, reverse=True)

    bins = []
    contents = []

    for item in sorted_items:

        best_index = -1
        best_space = float("inf")

        for i in range(len(bins)):

            if bins[i] >= item:

                remaining = bins[i] - item

                if remaining < best_space:
                    best_space = remaining
                    best_index = i

        if best_index != -1:

            bins[best_index] -= item
            contents[best_index].append(item)

        else:

            bins.append(capacity - item)
            contents.append([item])

    return contents


def display_bins(name, bins):

    print(f"\n{name}: {len(bins)} bins")

    for i, bin_items in enumerate(bins, 1):

        used = sum(bin_items)

        print(
            f"Bin {i}: "
            f"{[round(x, 1) for x in bin_items]} "
            f"| Used = {used:.1f}"
        )


# Main program

items = [
    0.5, 0.7, 0.3, 0.9, 0.2,
    0.6, 0.8, 0.4, 0.1, 0.5
]

capacity = 1.0

lower_bound = int((sum(items) + capacity - 1) // capacity)

print("Items:", items)
print("Bin Capacity:", capacity)
print("Total Weight:", sum(items))
print("Lower Bound:", lower_bound)


ff = first_fit(items, capacity)
ffd = first_fit_decreasing(items, capacity)
bfd = best_fit_decreasing(items, capacity)


display_bins("First Fit (FF)", ff)
display_bins("First Fit Decreasing (FFD)", ffd)
display_bins("Best Fit Decreasing (BFD)", bfd)


print("\nSummary")
print("-------------------------")
print("Lower Bound :", lower_bound)
print("FF          :", len(ff))
print("FFD         :", len(ffd))
print("BFD         :", len(bfd))