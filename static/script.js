const container = document.getElementById("items-container");
const message = document.getElementById("message");

let chart = null;

function addItem(name = "", weight = "", value = "") {
    const row = document.createElement("div");
    row.className = "item-row";

    row.innerHTML = `
        <input class="item-name" placeholder="Item name" value="${name}">
        <input class="item-weight" type="number" min="1" placeholder="Weight" value="${weight}">
        <input class="item-value" type="number" min="0" placeholder="Value" value="${value}">
        <button type="button" class="remove-btn">Remove</button>
    `;

    row.querySelector(".remove-btn").addEventListener("click", () => {
        row.remove();
    });

    container.appendChild(row);
}

addItem("Laptop", 5, 60);
addItem("Book", 3, 40);
addItem("Phone", 2, 30);
addItem("Camera", 4, 50);

document.getElementById("add-item").addEventListener("click", () => {
    addItem();
});

document.getElementById("solve-btn").addEventListener("click", solveProblem);

async function solveProblem() {
    message.textContent = "";

    const capacity = Number(document.getElementById("capacity").value);

    const rows = [...document.querySelectorAll(".item-row")];

    const names = rows.map(row => row.querySelector(".item-name").value.trim());
    const weights = rows.map(row => Number(row.querySelector(".item-weight").value));
    const values = rows.map(row => Number(row.querySelector(".item-value").value));

    if (!Number.isInteger(capacity) || capacity < 0) {
        message.textContent = "Enter a valid capacity.";
        return;
    }

    if (rows.length === 0 || names.some(x => !x) ||
        weights.some(x => !Number.isInteger(x) || x <= 0) ||
        values.some(x => !Number.isInteger(x) || x < 0)) {
        message.textContent = "Please enter valid item names, weights and values.";
        return;
    }

    const button = document.getElementById("solve-btn");
    button.disabled = true;
    button.textContent = "Calculating...";

    try {
        const response = await fetch("/solve", {
            method: "POST",
            headers: {"Content-Type": "application/json"},
            body: JSON.stringify({names, weights, values, capacity})
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || "Something went wrong");
        }

        displayResults(data);

    } catch (error) {
        message.textContent = error.message;
    } finally {
        button.disabled = false;
        button.textContent = "Solve Problem";
    }
}

function displayResults(data) {
    document.getElementById("results").classList.remove("hidden");

    document.getElementById("max-value").textContent = data.maximum_value;
    document.getElementById("total-weight").textContent = data.total_weight;

    const selected = document.getElementById("selected-items");

    selected.innerHTML = data.selected_items.length
        ? data.selected_items.map(item =>
            `<p>${escapeHTML(item.name)} — Weight: ${item.weight}, Value: ${item.value}</p>`
          ).join("")
        : "<p>No items selected.</p>";

    const performance = document.getElementById("performance");

    const algorithms = [
        ["Recursive", data.results.recursive],
        ["Memoization", data.results.memoization],
        ["Tabulation", data.results.tabulation]
    ];

    performance.innerHTML = algorithms.map(([name, result]) =>
        `<p><strong>${name}:</strong> Value = ${result.value} | Time = ${(result.time * 1000).toFixed(4)} ms</p>`
    ).join("");

    drawChart(algorithms);
    drawTable(data.dp_table);

    document.getElementById("results").scrollIntoView({behavior: "smooth"});
}

function drawChart(algorithms) {
    const ctx = document.getElementById("performance-chart");

    if (chart) chart.destroy();

    chart = new Chart(ctx, {
        type: "bar",
        data: {
            labels: algorithms.map(item => item[0]),
            datasets: [{
                label: "Execution Time (ms)",
                data: algorithms.map(item => item[1].time * 1000)
            }]
        },
        options: {
            responsive: true,
            scales: {
                y: {beginAtZero: true}
            }
        }
    });
}

function drawTable(data) {
    const container = document.getElementById("dp-table");

    let html = "<table><tbody>";

    data.forEach((row, index) => {
        html += "<tr>";
        html += `<th>Item ${index}</th>`;
        row.forEach(value => {
            html += `<td>${value}</td>`;
        });
        html += "</tr>";
    });

    html += "</tbody></table>";
    container.innerHTML = html;
}

function escapeHTML(value) {
    return value.replace(/[&<>"']/g, char => ({
        "&": "&amp;",
        "<": "&lt;",
        ">": "&gt;",
        '"': "&quot;",
        "'": "&#39;"
    })[char]);
}
