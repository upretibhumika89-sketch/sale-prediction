
// Get prediction form
const form = document.getElementById("predictionForm");

const predictBtn = document.getElementById("predictBtn");

// Load model performance metrics
async function loadMetrics() {
    try {
        const response = await fetch("/metrics");

        if (!response.ok) {
            throw new Error("Could not load metrics");
        }

        const metrics = await response.json();

        document.getElementById("r2").textContent =
            metrics.r2.toFixed(3);

        document.getElementById("mae").textContent =
            metrics.mae.toFixed(3);

        document.getElementById("rmse").textContent =
            metrics.rmse.toFixed(3);

        document.getElementById("cv").textContent =
            metrics.cv_score.toFixed(3);

    } catch (error) {
        console.error(error);
    }
}

// Update budget visualization
function updateChart(tv, radio, newspaper) {

    const maxBudget = Math.max(tv, radio, newspaper, 1);

    document.getElementById("tvBar").style.width =
        (tv / maxBudget * 100) + "%";

    document.getElementById("radioBar").style.width =
        (radio / maxBudget * 100) + "%";

    document.getElementById("newsBar").style.width =
        (newspaper / maxBudget * 100) + "%";

    document.getElementById("tvValue").textContent =
        tv.toFixed(2);

    document.getElementById("radioValue").textContent =
        radio.toFixed(2);

    document.getElementById("newsValue").textContent =
        newspaper.toFixed(2);
}

// Handle prediction
form.addEventListener("submit", async function(event) {

    event.preventDefault();

    const tv = Number(document.getElementById("tv").value);

    const radio = Number(document.getElementById("radio").value);

    const newspaper = Number(
        document.getElementById("newspaper").value
    );

    if (
        !Number.isFinite(tv) ||
        !Number.isFinite(radio) ||
        !Number.isFinite(newspaper) ||
        tv < 0 || radio < 0 || newspaper < 0
    ) {
        alert("Please enter valid non-negative budget values.");
        return;
    }

    predictBtn.disabled = true;
    predictBtn.textContent = "Predicting...";

    document.getElementById("resultMessage").textContent =
        "Your prediction is being calculated...";

    try {

        const response = await fetch("/predict", {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                TV: tv,
                Radio: radio,
                Newspaper: newspaper
            })

        });

        const result = await response.json();

        if (!response.ok) {
            throw new Error(result.error || "Prediction failed");
        }

        // Display prediction
        document.getElementById("resultValue").textContent =
            result.prediction.toFixed(2);

        document.getElementById("resultMessage").textContent =
            "Sales prediction generated successfully!";

        // Update chart
        updateChart(tv, radio, newspaper);

    } catch (error) {

        document.getElementById("resultMessage").textContent =
            error.message;

        document.getElementById("resultValue").textContent = "--";

    } finally {

        predictBtn.disabled = false;
        predictBtn.textContent = "Predict Sales →";

    }

});

// Load metrics when website opens
loadMetrics();
