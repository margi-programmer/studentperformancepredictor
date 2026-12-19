import joblib
import pandas as pd

# Load saved model
model = joblib.load("models/model.pkl")

# Load saved scaler
scaler = joblib.load("models/scaler.pkl")

print("Model loaded successfully!")
print("Scaler loaded successfully!")

# Create sample student data
sample_student = pd.DataFrame({
    "Hours_Studied": [7],
    "Attendance": [90],
    "Previous_Score": [80],
    "Sleep_Hours": [7],
    "Practice_Papers": [6]
})

# Scale sample data
sample_scaled = scaler.transform(sample_student)

# Predict performance
prediction = model.predict(sample_scaled)

print("\nPredicted Performance Index:")
print(prediction[0])