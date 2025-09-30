# EDA Pipeline on Titanic Dataset

A professional exploratory data analysis project using seaborn and matplotlib, ready for interviews and portfolio.

---

## EDA Steps

1. **Data Loading:** Import the Titanic dataset using pandas.
2. **Data Cleaning:** Handle missing values (fill missing Age with median, Embarked with mode), and check for incorrect types or outliers.
3. **Feature Overview:** Display column names, data types, unique values, and summary statistics.
4. **Univariate Analysis:** Explore the distribution of single features such as Age, Fare, Sex, and Pclass.
5. **Bivariate Analysis:** Examine relationships between features (e.g., Survival vs. Sex, Survival vs. Pclass).
6. **Visualization:** Use seaborn and matplotlib for clear, insightful data visualizations.
7. **Correlation Analysis:** Visualize feature correlations using a heatmap.
8. **Insights:** Summarize the key insights and findings from the analysis.

---

## Visualizations

Below are some key plots generated during the EDA process:

### 1. Survival Count by Sex
![Survival by Sex](notebooks/survival_by_sex.png)

### 2. Age Distribution
![Age Distribution](notebooks/age_distribution.png)

### 3. Fare by Passenger Class
![Fare by Pclass](notebooks/fare_by_pclass.png)

### 4. Correlation Heatmap
![Correlation Heatmap](notebooks/correlation_heatmap.png)

---

## Project Structure

```
eda-titanic/
├── data/
│   └── titanic.csv
├── notebooks/
│   ├── titanic_eda_pipeline.ipynb
│   ├── survival_by_sex.png
│   ├── age_distribution.png
│   ├── fare_by_pclass.png
│   └── correlation_heatmap.png
├── src/
│   └── eda_pipeline.py
├── main.py
├── requirements.txt
└── README.md
```

---

## How to Run

1. **Install requirements**  
   ```sh
   pip install -r requirements.txt
   ```

2. **Run EDA pipeline as a script**  
   ```sh
   python main.py
   ```
   This will generate and save all visualization images in the `notebooks/` folder.

3. **Or explore step-by-step in Jupyter Notebook**  
   Open `notebooks/titanic_eda_pipeline.ipynb` in Jupyter or VS Code.

---

## Features

- Complete EDA pipeline with code and notebook
- Data cleaning, analysis, and visualization using pandas, seaborn, and matplotlib
- All plots and findings are saved and shown in the README for quick reference
- Ready to showcase in interviews and on GitHub portfolio

---

## Dataset

- [Titanic Dataset on Kaggle](https://www.kaggle.com/c/titanic/data)

--