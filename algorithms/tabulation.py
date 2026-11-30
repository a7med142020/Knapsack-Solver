def knapsack_tabulation(weights, values, capacity):

    n = len(weights)

    # Create DP table
    dp = [[0 for _ in range(capacity + 1)]
          for _ in range(n + 1)]

    # Fill the table
    for i in range(1, n + 1):

        for w in range(capacity + 1):

            if weights[i - 1] <= w:

                include = values[i - 1] + dp[i - 1][w - weights[i - 1]]

                exclude = dp[i - 1][w]

                dp[i][w] = max(include, exclude)

            else:

                dp[i][w] = dp[i - 1][w]

    return dp[n][capacity], dp


if __name__ == "__main__":

    weights = [5, 3, 2, 4]
    values = [60, 40, 30, 50]
    capacity = 10

    result, table = knapsack_tabulation(
        weights, values, capacity
    )

    print("Maximum Value:", result)

    print("\nDP Table:")

    for row in table:
        print(row)
