import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error
from sklearn.metrics import mean_squared_error
from sklearn.metrics import root_mean_squared_error
from sklearn.metrics import r2_score

#read dataset
df=pd.read_csv("dataset/student_data.csv")

#remove missing data
df=df.dropna()

#separate features and target
X=df.drop("Performance_Index",axis=1)
y=df["Performance_Index"]

#Split data
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)
#Feature scaling
scaler=StandardScaler()

X_train_scaled=scaler.fit_transform(X_train)
X_test_scaled=scaler.transform(X_test)

#create linear regression model
model=LinearRegression()

#train the model
model.fit(X_train_scaled,y_train)

print("Model training completed successfully!")

# Make predictions on test data
y_pred = model.predict(X_test_scaled)

print("\nPredicted Performance:")
print(y_pred)

# Compare actual and predicted values

comparison = pd.DataFrame({
    "Actual Performance": y_test.values,
    "Predicted Performance": y_pred
})

print("\nActual vs Predicted Performance:")
print(comparison)

#calculate mean absoulte error
mae=mean_absolute_error(y_test,y_pred)

print("\n Mean Absolute Error (MAE):")
print(mae)

#calculate mean sqaured error
mse=mean_squared_error(y_test,y_pred)

print("\n Mean Sqaured Error (MSE) :")
print(mse)

# Calculate Root Mean Squared Error
rmse = root_mean_squared_error(y_test, y_pred)

print("\nRoot Mean Squared Error (RMSE):")
print(rmse)
# Calculate R² Score
r2 = r2_score(y_test, y_pred)

print("\nR² Score:")
print(r2)

# =====================================
# Final Model Evaluation Summary
# =====================================

print("\n========== MODEL EVALUATION ==========")
print("MAE  :", mae)
print("MSE  :", mse)
print("RMSE :", rmse)
print("R²   :", r2)
print("======================================")

# Save Model and Scaler

joblib.dump(model, "models/model.pkl")
joblib.dump(scaler, "models/scaler.pkl")

print("\nModel and scaler saved successfully!")