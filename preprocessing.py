import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

# Read dataset
df = pd.read_csv("dataset/student_data.csv")

# Separate features and target
X = df.drop("Performance_Index", axis=1)
y = df["Performance_Index"]

# Split data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)
# Feature Scaling
scaler = StandardScaler()

X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# Display features
print("Features (X):")
print(X.head())

# Display target
print("\nTarget (y):")
print(y.head())

# Display shapes
print("\nShape of X:", X.shape)
print("Shape of y:", y.shape)
print("\nTraining data:")
print("X_train:", X_train.shape)
print("y_train:", y_train.shape)

print("\nTesting data:")
print("X_test:", X_test.shape)
print("y_test:", y_test.shape)

print("\nScaled Training Data:")
print(X_train_scaled)

print("\nScaled Testing Data:")
print(X_test_scaled)

# Final Preprocessing Check

print("\nFinal Preprocessing Check")

print("X_train_scaled shape:", X_train_scaled.shape)
print("X_test_scaled shape:", X_test_scaled.shape)

print("y_train shape:", y_train.shape)
print("y_test shape:", y_test.shape)

print("\nPreprocessing completed successfully!")