# Analyzing Data with Pandas and Visualizing Results with Matplotlib

## 📌 Project Overview

This project demonstrates data analysis and visualization using **Pandas** and **Matplotlib** (with Seaborn for styling).  
The dataset `students.csv` contains student IDs, names, classes, and their scores in **Math, English, and Science**.

The workflow covers:

- Data loading and exploration
- Basic analysis (statistics & grouping)
- Visualization with multiple chart types
- Findings and insights

---

## 🗂️ Dataset

**File:** `students.csv`

**Columns:**

- `StudentID` – unique identifier
- `Name` – student name
- `Class` – class level (Form1, Form2, Form3)
- `Math`, `English`, `Science` – subject scores

---

## 🔍 Tasks Completed

### 1. Data Loading & Exploration

- Loaded dataset using `pandas.read_csv()`.
- Displayed first rows with `.head()`.
- Checked data structure with `.info()` and `.isnull().sum()`.
- Verified dataset had **no missing values**.

### 2. Basic Data Analysis

- Computed statistics with `.describe()`.
- Grouped by `Class` to calculate average subject scores.
- Key insights:
  - **Form1** excels in Science.
  - **Form2** excels in English.
  - **Form3** has balanced but slightly lower averages.

### 3. Data Visualization

- **Line Chart** – Math scores trend across students.
- **Bar Chart** – Average Science score per Class.
- **Histogram** – Distribution of English scores.
- **Scatter Plot** – Relationship between Math & Science scores.

---

## 📊 Findings & Observations

1. Dataset includes **10 students** with complete data.
2. **Form1 students** are strong in Science (~86 avg).
3. **Form2 students** perform best in English (~84 avg).
4. **Form3 students** show balanced performance but weaker Math scores.
5. Math and Science scores show a **positive correlation**.

---
