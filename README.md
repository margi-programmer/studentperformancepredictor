# Student Performance Predictor

## 1. Project Title

Student Performance Predictor using Machine Learning

---

## 2. Project Description

Student Performance Predictor is a Machine Learning based web application
that predicts a student's Performance Index based on different academic
and lifestyle factors.

The application uses Linear Regression to predict student performance.

The user enters:

- Hours Studied
- Attendance
- Previous Score
- Sleep Hours
- Practice Papers

The trained Machine Learning model processes these inputs and predicts
the student's Performance Index.

---

## 3. Objective

The main objectives of this project are:

1. To analyse student performance data.
2. To identify relationships between student factors and performance.
3. To preprocess the dataset.
4. To train a Machine Learning model.
5. To evaluate the trained model.
6. To save the trained model for future predictions.
7. To create a web interface using Flask.
8. To predict student performance using user input.

---

## 4. Technologies Used

### Programming Language

- Python

### Libraries

- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Joblib

### Machine Learning Algorithm

- Linear Regression

### Web Framework

- Flask

### Frontend

- HTML
- CSS

### Development Environment

- Visual Studio Code

---

## 5. Dataset

The project uses a student performance dataset.

The dataset contains the following columns:

| Column | Description |
|---|---|
| Hours_Studied | Number of hours studied by the student |
| Attendance | Student attendance percentage |
| Previous_Score | Student's previous score |
| Sleep_Hours | Number of hours the student sleeps |
| Practice_Papers | Number of practice papers completed |
| Performance_Index | Target value representing student performance |

---

## 6. Project Workflow

The project follows these steps:

1. Dataset Collection
2. Data Loading
3. Data Cleaning
4. Exploratory Data Analysis
5. Data Visualization
6. Feature Selection
7. Train-Test Split
8. Feature Scaling
9. Model Training
10. Model Prediction
11. Model Evaluation
12. Model Saving
13. Flask Web Application
14. Student Performance Prediction

---

## 7. Data Visualization

The following visualizations were performed:

### Histogram

Used to understand the distribution of study hours.

### Scatter Plot

Used to understand the relationship between Hours Studied
and Performance Index.

### Box Plot

Used to understand the distribution and possible outliers
in Hours Studied.

### Correlation Heatmap

Used to understand the correlation between different variables.

### Pair Plot

Used to visualize relationships between multiple variables.

---

## 8. Machine Learning Model

The project uses Linear Regression.

The input features are:

- Hours Studied
- Attendance
- Previous Score
- Sleep Hours
- Practice Papers

The target variable is:

- Performance Index

The dataset is divided into training and testing data.

The training data is used to train the model and the testing data
is used to evaluate its performance.

---

## 9. Data Preprocessing

The following preprocessing steps were performed:

1. Missing values were removed.
2. Features and target were separated.
3. Dataset was divided into training and testing data.
4. StandardScaler was used for feature scaling.

---

## 10. Model Evaluation

The model was evaluated using:

- Mean Absolute Error (MAE)
- Mean Squared Error (MSE)
- Root Mean Squared Error (RMSE)
- R² Score

### Results

MAE:

0.7793

MSE:

0.9464

RMSE:

0.9729

R² Score:

0.9779

---

## 11. Model Saving

The trained model and scaler were saved using Joblib.

Files:

- model.pkl
- scaler.pkl

These files allow the application to load the trained model
without training it again every time.

---

## 12. Flask Web Application

A Flask web application was created to allow users to enter
student information.

The application takes five inputs:

1. Hours Studied
2. Attendance
3. Previous Score
4. Sleep Hours
5. Practice Papers

After clicking the Predict Performance button, the application
uses the trained model and displays the predicted Performance Index.

---

## 13. Project Structure

Studentperformancepredictor/

├── dataset/

│   └── student_data.csv

├── models/

│   ├── model.pkl

│   └── scaler.pkl

├── notebooks/

├── static/

│   └── css/

│       └── style.css

├── templates/

│   └── index.html

├── app.py

├── analysis.py

├── train_model.py

├── predict.py

├── test.py

├── requirements.txt

└── README.md

---

## 14. How to Run the Project

### Step 1: Open the project folder

Open the project in Visual Studio Code.

### Step 2: Install required libraries

Run:

pip install -r requirements.txt

### Step 3: Run the Flask application

Run:

python app.py

### Step 4: Open the application

Open the browser and visit:

http://127.0.0.1:5000

### Step 5: Enter student information

Enter the required student information and click:

Predict Performance

The application will display the predicted Performance Index.

---

## 15. Example Prediction

Example input:

Hours Studied: 7

Attendance: 90

Previous Score: 85

Sleep Hours: 7

Practice Papers: 8

The model will calculate and display the predicted Performance Index.

---

## 16. Future Scope

The project can be improved in the future by:

- Using a larger dataset.
- Trying different Machine Learning algorithms.
- Adding more student features.
- Improving the web interface.
- Adding graphs to the web application.
- Deploying the application online.
- Adding student performance reports.
- Adding user login functionality.

---

## 17. Conclusion

The Student Performance Predictor demonstrates how Machine Learning
can be used to predict student performance based on academic and
lifestyle factors.

The project covers data analysis, visualization, preprocessing,
Machine Learning, model evaluation, model saving, and Flask web
application development.