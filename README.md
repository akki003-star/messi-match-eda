# ⚽ Messi Match Data Cleaning & Exploratory Data Analysis (EDA)

## 1. Project Overview

This project focuses on Data Cleaning and Exploratory Data Analysis (EDA) using Python.

The main objective is to understand football match performance data, identify data quality issues, clean the dataset, perform statistical analysis, create visualizations, and discover meaningful business insights.

This project demonstrates practical Data Analytics and Data Science skills using Python libraries.

**Note:** This is a synthetic practice dataset created for learning and portfolio purposes. It does not represent verified historical Lionel Messi match statistics.

---

## 2. Project Objectives

The main objectives are:

- Understand the structure of a dataset.
- Identify missing and duplicate values.
- Correct inconsistent data.
- Handle incorrect data types.
- Detect invalid numerical values.
- Perform statistical analysis.
- Explore relationships between variables.
- Create meaningful visualizations.
- Identify at least five insights.
- Prepare data for further Machine Learning applications.

---

## 3. Technologies and Libraries Used

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Pandas | Data manipulation and cleaning |
| NumPy | Numerical operations |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| Scikit-learn | Machine Learning |
| Jupyter Notebook | Writing and executing Python code |
| Excel | Dataset storage |
| VS Code | Development environment |
| Git & GitHub | Version control and project publishing |

### Python Libraries

**Pandas**

Used to read datasets, identify missing values, remove duplicates, clean columns, and perform data analysis.

**NumPy**

Used for numerical calculations and handling missing values.

**Matplotlib**

Used to create charts such as histograms, bar charts, and scatter plots.

**Seaborn**

Used to create statistical visualizations such as box plots, histograms, pair plots, and heatmaps.

**Scikit-learn**

Used for basic Machine Learning experiments.

---

## 4. Dataset Description

The dataset contains football match performance information.

### Dataset Columns

| Column Name | Description |
|---|---|
| Match_ID | Unique match identification number |
| Match_Date | Date of the match |
| Player | Player name |
| Club | Player's club |
| Opponent | Opponent team |
| Competition | Football competition |
| Season | Football season |
| Minutes_Played | Minutes played in the match |
| Goals | Number of goals |
| Assists | Number of assists |
| Shots | Total shots |
| Shots_On_Target | Shots that reached the target |
| Pass_Accuracy_% | Passing accuracy percentage |
| Match_Rating | Player performance rating |
| Result | Match result (Win, Loss, Draw) |

---

## 5. Project Folder Structure

```text
messi_match_eda/
│
├── Dataset/
│   ├── Messi_Raw_Dataset.xlsx
│   
│
├── Notebooks/
│   ├── Data_Cleaning.ipynb
│   ├── Exploratory_Data_Analysis.ipynb
│   ├── messi_cleaned_data.csv
│   ├── messi_cleaned_data.xlsx
│   ├── messi_Cleand_Dataset.xlsx
│
│
│
│
├── Visualizations/
│   ├── Goals_Distribution.png
│   ├── Match_Results.png
│   ├── Match_Rating.png
│   ├── Shots_vs_Goals.png
│   ├── Rating_by_Result.png
│   ├── Goals_by_Competition.png
│   └── Correlation_Heatmap.png
│
└── README.md
```

---

# 6. Data Cleaning Process

Data cleaning is the process of identifying and correcting errors, inconsistencies, and missing values in a dataset.

The following techniques were explored in this project.

### 6.1 Loading the Dataset

```python
import pandas as pd

df = pd.read_excel("Messi_Raw_Dataset.xlsx")

df.head()
```

**Explanation:**

- `import pandas as pd` imports the Pandas library.
- `pd.read_excel()` loads the Excel dataset.
- `df.head()` displays the first five rows.

### 6.2 Understanding the Dataset

```python
df.shape
df.info()
df.describe()
df.columns
```

**Explanation:**

- `df.shape` displays the number of rows and columns.
- `df.info()` displays column names, data types, and non-null counts.
- `df.describe()` displays statistical information.
- `df.columns` displays all column names.

### 6.3 Handling Missing Values

```python
df.isnull().sum()
```

Identifies the number of missing values in each column.

To find missing records:

```python
df[df["Goals"].isnull()]
```

This displays rows where the Goals column contains missing values.

### 6.4 Handling Duplicate Records

```python
df.duplicated().sum()
```

Counts completely duplicated rows.

To remove exact duplicate rows:

```python
df = df.drop_duplicates()
```

### 6.5 Correcting Column Names

```python
df.columns = df.columns.str.strip()
```

Removes unwanted spaces from column names.

### 6.6 Removing Unwanted Spaces

```python
df["Player"] = df["Player"].str.strip()
```

Removes spaces at the beginning and end of player names.

### 6.7 Converting Data Types

```python
df["Goals"] = pd.to_numeric(
    df["Goals"],
    errors="coerce"
)
```

Converts the Goals column into numeric values.

Invalid text values are converted into missing values (`NaN`).

### 6.8 Handling Inconsistent Values

Example:

```python
df["Player"] = df["Player"].replace({
    "Messi": "Lionel Messi",
    "Leo Messi": "Lionel Messi"
})
```

Standardizes different versions of the same player name.

### 6.9 Handling Invalid Values

Example:

```python
df.loc[df["Goals"] < 0, "Goals"] = np.nan
```

Identifies negative goal values and converts them into missing values.

### 6.10 Handling Missing Values

Example:

```python
median_value = df["Match_Rating"].median()

df["Match_Rating"] = df["Match_Rating"].fillna(median_value)
```

Uses median imputation to fill missing Match_Rating values.

Imputation should only be applied when appropriate and documented.

### 6.11 Saving the Cleaned Dataset

```python
df.to_excel(
    "../Dataset/Messi_Cleaned_Dataset.xlsx",
    index=False
)
```

Saves the cleaned dataset into an Excel file.

---

# 7. Exploratory Data Analysis (EDA)

EDA is the process of understanding data through statistical calculations and visualizations.

The following techniques are used.

### 7.1 Statistical Analysis

```python
df.describe()
```

Statistical analysis helps understand:

- Mean
- Median
- Standard deviation
- Minimum value
- Maximum value
- Quartiles

### 7.2 Univariate Analysis

Univariate analysis means analyzing one variable at a time.

Example: Goals distribution.

```python
import matplotlib.pyplot as plt
import seaborn as sns

plt.figure(figsize=(8, 5))

sns.histplot(
    data=df,
    x="Goals",
    bins=10,
    kde=True
)

plt.title("Distribution of Goals")
plt.xlabel("Goals")
plt.ylabel("Number of Matches")

plt.show()
```

This visualization helps understand how frequently different goal counts occur.

### 7.3 Bivariate Analysis

Bivariate analysis means studying the relationship between two variables.

Example: Shots vs Goals.

```python
sns.scatterplot(
    data=df,
    x="Shots",
    y="Goals",
    hue="Result"
)

plt.title("Shots vs Goals")
plt.show()
```

This helps investigate the relationship between shots and goals.

### 7.4 Multivariate Analysis

Multivariate analysis means studying multiple variables together.

```python
columns = [
    "Goals",
    "Assists",
    "Shots",
    "Match_Rating",
    "Pass_Accuracy_%"
]

sns.pairplot(df[columns].dropna())

plt.show()
```

This helps explore relationships among multiple performance variables.

### 7.5 Correlation Analysis

Correlation analysis measures the strength and direction of linear relationships between numerical variables.

```python
correlation = df.select_dtypes(
    include="number"
).corr()

sns.heatmap(
    correlation,
    annot=True,
    cmap="coolwarm"
)

plt.title("Correlation Heatmap")
plt.show()
```

Correlation values range from -1 to +1.

- +1: Perfect positive correlation.
- 0: No linear correlation.
- -1: Perfect negative correlation.

**Important:** Correlation does not necessarily mean causation.

---

# 8. Business Insights

The objective is to identify at least five insights from the dataset.

The following questions guide the analysis:

| No. | Business Question | Analysis |
|---|---|---|
| 1 | How consistent is goal-scoring performance? | Goals Distribution |
| 2 | Which competition has the highest average goals? | Competition vs Goals |
| 3 | Is there a relationship between shots and goals? | Shots vs Goals |
| 4 | Does match rating differ across match results? | Match Rating vs Result |
| 5 | Is passing accuracy associated with match rating? | Correlation Analysis |

### Why are these insights important?

These findings can help understand:

- Player performance.
- Goal-scoring consistency.
- Shooting effectiveness.
- Performance differences across competitions.
- Relationships between passing accuracy and match ratings.

Actual findings and numerical results should be added after completing the analysis.

---

# 9. How to Run This Project

Follow these steps to run the project on your computer.

### Step 1: Clone the Repository

```bash
git clone https://github.com/akki003-star/messi-match-eda.git
```

### Step 2: Open the Project

```bash
cd messi-match-eda
```

### Step 3: Create a Virtual Environment

```bash
python -m venv .venv
```

### Step 4: Activate the Environment

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### Step 5: Install Required Libraries

```bash
python -m pip install pandas numpy matplotlib seaborn scikit-learn openpyxl jupyter
```

### Step 6: Open VS Code

```bash
code .
```

### Step 7: Run the Notebooks

Open:

1. `Data_Cleaning.ipynb`
2. `Exploratory_Data_Analysis.ipynb`

Run the notebook cells in order.

---

# 10. Skills Demonstrated

Through this project, I practiced:

- Python Programming
- Data Cleaning
- Data Preprocessing
- Missing Value Handling
- Duplicate Detection
- Data Type Conversion
- Statistical Analysis
- Exploratory Data Analysis
- Univariate Analysis
- Bivariate Analysis
- Multivariate Analysis
- Correlation Analysis
- Data Visualization
- Business Insights
- Pandas and NumPy
- Matplotlib and Seaborn
- Git and GitHub

---

# 11. Future Improvements

Possible future improvements include:

- Perform advanced statistical analysis.
- Explore additional football performance metrics.
- Build Machine Learning models.
- Compare different classification algorithms.
- Develop an interactive dashboard using Power BI or Streamlit.
- Add more reliable, verified historical match data.

---

# 12. Project Repository

**GitHub Repository:**

https://github.com/akki003-star/messi-match-eda

**streamit link **

[messi-match-eda ∙ main ∙ Dashboard/app.py](https://share.streamlit.io/)

---

## Conclusion

This project helped me understand the complete process of data cleaning and exploratory data analysis using Python.

I learned how to identify data quality problems, clean inconsistent values, analyze numerical and categorical variables, create visualizations, and interpret data to discover meaningful insights.

This project represents my practical learning journey as an aspiring Data Analyst and Data Scientist.


**Thank you for visiting my project!**
