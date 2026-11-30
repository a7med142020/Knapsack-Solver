def knapsack_recursive(weights, values, capacity, n):

    if n == 0 or capacity == 0:
        return 0

    if weights[n - 1] > capacity:
        return knapsack_recursive(
            weights, values, capacity, n - 1
        )

    exclude = knapsack_recursive(
        weights, values, capacity, n - 1
    )

    include = values[n - 1] + knapsack_recursive(
        weights, values,
        capacity - weights[n - 1], n - 1
    )

    return max(include, exclude)


if __name__ == "__main__":

    weights = [5, 3, 2, 4]
    values = [60, 40, 30, 50]
    capacity = 10

    result = knapsack_recursive(
        weights, values, capacity, len(weights)
    )

    print("Maximum Value:", result)
