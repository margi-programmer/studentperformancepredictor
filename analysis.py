import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Show all columns
pd.set_option("display.max_columns", None)

# Read dataset
df = pd.read_csv("dataset/student_data.csv")

# Remove empty rows
df = df.dropna()

# Display first 5 rows
print(df.head())

# Histogram of Hours Studied

plt.figure(figsize=(8,5))

plt.hist(df["Hours_Studied"], bins=5)

plt.title("Distribution of Study Hours")
plt.xlabel("Hours Studied")
plt.ylabel("Number of Students")

plt.show()

# Scatter Plot
plt.figure(figsize=(8,5))

plt.scatter(df["Hours_Studied"], df["Performance_Index"], color="red", s=80)

plt.title("Hours Studied vs Performance Index")
plt.xlabel("Hours Studied")
plt.ylabel("Performance Index")

plt.show()

# Box Plot

plt.figure(figsize=(8,5))

plt.boxplot(df["Hours_Studied"])

plt.title("Box Plot of Hours Studied")
plt.ylabel("Hours Studied")

plt.show()

# Correlation Heatmap

plt.figure(figsize=(8,5))

correlation = df.corr()

sns.heatmap(correlation, annot=True)

plt.title("Correlation Heatmap")

plt.show()

# Pair Plot

sns.pairplot(df)

plt.show()