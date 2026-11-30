from functools import lru_cache


def knapsack_memoization(weights, values, capacity):

    n = len(weights)

    @lru_cache(maxsize=None)
    def solve(i, remaining_capacity):

        if i == n or remaining_capacity == 0:
            return 0

        if weights[i] > remaining_capacity:
            return solve(i + 1, remaining_capacity)

        exclude = solve(i + 1, remaining_capacity)

        include = values[i] + solve(
            i + 1,
            remaining_capacity - weights[i]
        )

        return max(include, exclude)

    result = solve(0, capacity)

    return result


if __name__ == "__main__":

    weights = [5, 3, 2, 4]
    values = [60, 40, 30, 50]
    capacity = 10

    result = knapsack_memoization(
        weights, values, capacity
    )

    print("Maximum Value:", result)
