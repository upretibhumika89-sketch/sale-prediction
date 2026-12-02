from flask import Flask, render_template, request, jsonify
import pandas as pd
import joblib
import numpy as np

app = Flask(__name__)

# Load saved bundle and extract model + feature names
project = joblib.load("sales_prediction_model.pkl")

if isinstance(project, dict):
    model = project["model"]
    features = project.get("features", ["TV", "Radio", "Newspaper"])
else:
    model = project
    features = ["TV", "Radio", "Newspaper"]


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/metrics")
def metrics():
    if not isinstance(project, dict):
        return jsonify({"error": "Metrics not available in saved model file"}), 404

    return jsonify({
        "r2": float(project["r2"]),
        "mae": float(project["mae"]),
        "rmse": float(project["rmse"]),
        "cv_score": float(project["cv_score"])
    })


@app.route("/predict", methods=["POST"])
def predict():
    try:
        input_data = request.get_json()

        if not input_data:
            return jsonify({"error": "No input data received"}), 400

        tv = float(input_data["TV"])
        radio = float(input_data["Radio"])
        newspaper = float(input_data["Newspaper"])

        values = [tv, radio, newspaper]

        if not all(np.isfinite(values)):
            return jsonify({"error": "Please enter valid numerical values"}), 400

        if any(value < 0 for value in values):
            return jsonify({"error": "Budget cannot be negative"}), 400

        new_data = pd.DataFrame([[tv, radio, newspaper]], columns=features)
        prediction = model.predict(new_data)[0]

        return jsonify({
            "prediction": float(prediction),
            "status": "success"
        })

    except (KeyError, TypeError, ValueError):
        return jsonify({"error": "Invalid input. Please enter all three budgets."}), 400

    except Exception:
        app.logger.exception("Prediction error")
        return jsonify({"error": "Unable to generate prediction. Check server logs."}), 500


if __name__ == "__main__":
    app.run(debug=True, port=5000)