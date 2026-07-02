"""
CodeAlpha Data Analytics Internship
Task 2: Exploratory Data Analysis (EDA)
Dataset: Titanic Passenger Dataset

This script performs a full exploratory data analysis:
- Loads and inspects the dataset structure
- Checks data types and missing values
- Generates summary statistics
- Detects outliers
- Explores relationships between key variables
- Prints key insights to the console and saves a text report
"""

import pandas as pd
import numpy as np

pd.set_option('display.max_columns', None)
pd.set_option('display.width', 120)

# ----------------------------------------------------------------------
# 1. Load Data
# ----------------------------------------------------------------------
df = pd.read_csv('titanic.csv')

report_lines = []


def log(msg=""):
    print(msg)
    report_lines.append(str(msg))


log("=" * 70)
log("CODEALPHA DATA ANALYTICS - EXPLORATORY DATA ANALYSIS")
log("Dataset: Titanic Passenger Data")
log("=" * 70)

# ----------------------------------------------------------------------
# 2. Basic Structure
# ----------------------------------------------------------------------
log("\n--- 1. DATASET SHAPE ---")
log(f"Rows: {df.shape[0]}, Columns: {df.shape[1]}")

log("\n--- 2. COLUMN DATA TYPES ---")
log(df.dtypes.to_string())

log("\n--- 3. FIRST 5 ROWS ---")
log(df.head().to_string())

# ----------------------------------------------------------------------
# 3. Missing Values
# ----------------------------------------------------------------------
log("\n--- 4. MISSING VALUES PER COLUMN ---")
missing = df.isnull().sum()
missing_pct = (missing / len(df) * 100).round(2)
missing_df = pd.DataFrame({'Missing Count': missing, 'Missing %': missing_pct})
missing_df = missing_df[missing_df['Missing Count'] > 0].sort_values('Missing Count', ascending=False)
log(missing_df.to_string())

# ----------------------------------------------------------------------
# 4. Summary Statistics
# ----------------------------------------------------------------------
log("\n--- 5. NUMERICAL SUMMARY STATISTICS ---")
log(df.describe().to_string())

log("\n--- 6. CATEGORICAL COLUMN SUMMARY ---")
cat_cols = df.select_dtypes(include=['object', 'category', 'bool']).columns
for col in cat_cols:
    log(f"\n{col} - value counts:")
    log(df[col].value_counts(dropna=False).to_string())

# ----------------------------------------------------------------------
# 5. Outlier Detection (IQR method) for key numeric columns
# ----------------------------------------------------------------------
log("\n--- 7. OUTLIER DETECTION (IQR METHOD) ---")
for col in ['age', 'fare']:
    Q1 = df[col].quantile(0.25)
    Q3 = df[col].quantile(0.75)
    IQR = Q3 - Q1
    lower = Q1 - 1.5 * IQR
    upper = Q3 + 1.5 * IQR
    outliers = df[(df[col] < lower) | (df[col] > upper)]
    log(f"{col}: {len(outliers)} outliers detected (bounds: {lower:.2f} to {upper:.2f})")

# ----------------------------------------------------------------------
# 6. Key Relationships / Hypothesis Testing
# ----------------------------------------------------------------------
log("\n--- 8. SURVIVAL RATE BY KEY FACTORS ---")

log("\nSurvival rate by Sex:")
log(df.groupby('sex')['survived'].mean().round(3).to_string())

log("\nSurvival rate by Passenger Class:")
log(df.groupby('pclass')['survived'].mean().round(3).to_string())

log("\nSurvival rate by Embarkation Town:")
log(df.groupby('embark_town')['survived'].mean().round(3).to_string())

log("\nSurvival rate by Family Status (alone vs not alone):")
log(df.groupby('alone')['survived'].mean().round(3).to_string())

log("\nOverall Survival Rate:")
log(f"{df['survived'].mean():.3f}")

log("\nCorrelation between Age, Fare, Pclass and Survival:")
corr = df[['survived', 'age', 'fare', 'pclass', 'sibsp', 'parch']].corr()['survived'].sort_values(ascending=False)
log(corr.round(3).to_string())

# ----------------------------------------------------------------------
# 7. Key Insights Summary
# ----------------------------------------------------------------------
log("\n" + "=" * 70)
log("KEY INSIGHTS")
log("=" * 70)

female_rate = df[df.sex == 'female']['survived'].mean()
male_rate = df[df.sex == 'male']['survived'].mean()
class1_rate = df[df.pclass == 1]['survived'].mean()
class3_rate = df[df.pclass == 3]['survived'].mean()

insights = [
    f"1. Women had a much higher survival rate ({female_rate:.1%}) than men ({male_rate:.1%}).",
    f"2. First-class passengers survived at {class1_rate:.1%} vs only {class3_rate:.1%} for third class.",
    f"3. 'Age' has {missing['age']} missing values ({missing_pct['age']}%) - needs imputation before modeling.",
    f"4. 'Deck' has {missing['deck']} missing values ({missing_pct['deck']}%) - too sparse to be reliably useful.",
    "5. Fare shows significant right-skew with outliers among first-class passengers.",
    "6. Passengers traveling alone had a different survival pattern than those with family aboard.",
]
for i in insights:
    log(i)

# Save report to text file
with open('eda_report.txt', 'w') as f:
    f.write("\n".join(report_lines))

log("\nFull EDA report saved to eda_report.txt")
