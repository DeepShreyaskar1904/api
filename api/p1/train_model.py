import numpy as np
from sklearn.linear_model import LinearRegression
import joblib

# Dataset (Simple)
X = np.array([[1], [2], [3], [4], [5]])   # Study hours
y = np.array([35, 45, 55, 65, 75])        # Marks

# Model
model = LinearRegression()
model.fit(X, y)

# Save model
joblib.dump(model, "model.pkl")

print("✅ Model trained & saved")
