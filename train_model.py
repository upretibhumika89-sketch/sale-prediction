
import pandas as pd
import joblib
import numpy as np

from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score, mean_absolute_error, mean_squared_error

# Load dataset
data = pd.read_csv("Advertising.csv")

# Select features and target
X = data[["TV", "Radio", "Newspaper"]]
y = data["Sales"]

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Train model
model = LinearRegression()
model.fit(X_train, y_train)

# Evaluate model
predictions = model.predict(X_test)

r2 = r2_score(y_test, predictions)
mae = mean_absolute_error(y_test, predictions)
rmse = np.sqrt(mean_squared_error(y_test, predictions))

# Cross-validation
cv_scores = cross_val_score(model, X, y, cv=5, scoring="r2")
cv_score = cv_scores.mean()

# Save model and metrics
project = {
    "model": model,
    "features": ["TV", "Radio", "Newspaper"],
    "r2": float(r2),
    "mae": float(mae),
    "rmse": float(rmse),
    "cv_score": float(cv_score)
}

joblib.dump(project, "sales_prediction_model.pkl")

print("Model trained successfully!")
print("R2 Score:", round(r2, 4))
print("MAE:", round(mae, 4))
print("RMSE:", round(rmse, 4))
print("CV Score:", round(cv_score, 4))
print("Model saved successfully!")
