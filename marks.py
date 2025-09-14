

# Dataset: students.csv


#  Import libraries
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# make plots look nicer
sns.set(style="whitegrid")

# Task 1: Load and Explore the Dataset


try:
    # Load CSV file
    df = pd.read_csv("students.csv")
except FileNotFoundError:
    print("Error: students.csv file not found.")
except Exception as e:
    print(f"An error occurred: {e}")

# Show first few rows
print("First 5 rows of the dataset:")
print(df.head())

# Dataset structure
print("\nDataset Info:")
print(df.info())

# Check for missing values
print("\nMissing values in dataset:")
print(df.isnull().sum())

# Clean dataset (drop missing values if any)
df = df.dropna()

# ============================================
# Task 2: Basic Data Analysis
# ============================================

# Descriptive statistics
print("\nDescriptive statistics of numerical columns:")
print(df.describe())

# Grouping: average scores per class
avg_scores = df.groupby("Class")[["Math", "English", "Science"]].mean()
print("\nAverage scores per Class:")
print(avg_scores)

# Observations
"""
Observations:
1. Form1 has the highest average Science score.
2. Form2 students perform best in English.
3. Form3 students show balanced performance but slightly lower averages overall.
"""

# ============================================
# Task 3: Data Visualization
# ============================================

# 1. Line chart – Math scores across StudentID
plt.figure(figsize=(8,5))
plt.plot(df["StudentID"], df["Math"], marker="o", label="Math Scores")
plt.title("Math Scores Trend Across Students")
plt.xlabel("Student ID")
plt.ylabel("Math Score")
plt.legend()
plt.show()

# 2. Bar chart – Average Science scores per Class
plt.figure(figsize=(8,5))
avg_scores["Science"].plot(kind="bar", color="skyblue")
plt.title("Average Science Score per Class")
plt.xlabel("Class")
plt.ylabel("Average Science Score")
plt.show()

# 3. Histogram – Distribution of English scores
plt.figure(figsize=(8,5))
plt.hist(df["English"], bins=10, color="orange", edgecolor="black")
plt.title("Distribution of English Scores")
plt.xlabel("English Score")
plt.ylabel("Frequency")
plt.show()

# 4. Scatter plot – Math vs Science scores
plt.figure(figsize=(8,5))
plt.scatter(df["Math"], df["Science"], c="green", alpha=0.6)
plt.title("Math vs Science Scores")
plt.xlabel("Math Score")
plt.ylabel("Science Score")
plt.show()

# ============================================
# Findings & Observations
# ============================================

"""
1. Dataset has 10 students with no missing values.
2. Form1 students perform very well in Science (average ~86).
3. Form2 students perform strongly in English (average ~84).
4. Form3 students are fairly balanced but need improvement in Math.
5. The scatter plot shows a positive correlation between Math and Science scores.
"""
