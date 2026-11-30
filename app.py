from flask import Flask, request, jsonify, render_template
from algorithms.recursive import knapsack_recursive
from algorithms.memoization import knapsack_memoization
from algorithms.tabulation import knapsack_tabulation
import time

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/solve", methods=["POST"])
def solve():
    try:
        data = request.get_json()

        weights = data["weights"]
        values = data["values"]
        names = data["names"]
        capacity = data["capacity"]

        if not isinstance(capacity, int) or isinstance(capacity, bool) or capacity < 0:
            return jsonify({"error": "Capacity must be a non-negative integer"}), 400

        if not weights or len(weights) != len(values) or len(weights) != len(names):
            return jsonify({"error": "Invalid items data"}), 400

        numbers = weights + values

        if any(not isinstance(x, int) or isinstance(x, bool) for x in numbers):
            return jsonify({"error": "Weights and values must be integers"}), 400

        if any(w <= 0 for w in weights) or any(v < 0 for v in values):
            return jsonify({"error": "Weights must be positive and values non-negative"}), 400

        if any(not isinstance(name, str) or not name.strip() for name in names):
            return jsonify({"error": "Every item needs a name"}), 400

        start = time.perf_counter()
        recursive_result = knapsack_recursive(
            weights, values, capacity, len(weights)
        )
        recursive_time = time.perf_counter() - start

        start = time.perf_counter()
        memo_result = knapsack_memoization(weights, values, capacity)
        memo_time = time.perf_counter() - start

        start = time.perf_counter()
        tab_result, dp_table = knapsack_tabulation(
            weights, values, capacity
        )
        tab_time = time.perf_counter() - start

        # Recover selected items from the DP table
        selected = []
        remaining = capacity

        for i in range(len(weights), 0, -1):
            if dp_table[i][remaining] != dp_table[i - 1][remaining]:
                index = i - 1
                selected.append({
                    "name": names[index],
                    "weight": weights[index],
                    "value": values[index]
                })
                remaining -= weights[index]

        selected.reverse()

        return jsonify({
            "maximum_value": tab_result,
            "selected_items": selected,
            "total_weight": sum(item["weight"] for item in selected),
            "results": {
                "recursive": {
                    "value": recursive_result,
                    "time": recursive_time
                },
                "memoization": {
                    "value": memo_result,
                    "time": memo_time
                },
                "tabulation": {
                    "value": tab_result,
                    "time": tab_time
                }
            },
            "dp_table": dp_table
        })

    except Exception as error:
        return jsonify({"error": str(error)}), 400


if __name__ == "__main__":
    app.run(debug=True)
