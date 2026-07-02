# CodeAlpha_DataAnalytics

**Internship:** CodeAlpha Data Analytics Internship
**Tasks Completed:** Task 2 (Exploratory Data Analysis) + Task 3 (Data Visualization)
**Dataset:** Titanic Passenger Dataset (891 rows, 15 columns)

## 📁 Project Structure
```
CodeAlpha_DataAnalytics/
├── titanic.csv                 # Dataset used for analysis
├── eda_analysis.py             # Task 2: Exploratory Data Analysis script
├── eda_report.txt              # Full text output of the EDA
├── data_visualization.py       # Task 3: Data Visualization script
├── charts/                     # All generated visualizations (9 PNGs)
│   ├── 01_survival_count.png
│   ├── 02_survival_by_gender.png
│   ├── 03_survival_by_class.png
│   ├── 04_age_distribution.png
│   ├── 05_fare_by_class.png
│   ├── 06_survival_heatmap_class_gender.png
│   ├── 07_correlation_heatmap.png
│   ├── 08_survival_by_family_size.png
│   └── 09_dashboard_summary.png
└── README.md
```

## 🧭 Task 2 — Exploratory Data Analysis
Steps performed:
- Loaded and inspected dataset structure (shape, dtypes, sample rows)
- Checked missing values across all columns
- Generated summary statistics (numerical + categorical)
- Detected outliers in `age` and `fare` using the IQR method
- Explored survival rate by sex, class, embarkation town, and family status
- Computed correlations between key numeric variables and survival
- Summarized 6 key insights (see `eda_report.txt`)

**Run it:**
```bash
python eda_analysis.py
```

## 📊 Task 3 — Data Visualization
Nine visualizations were created using **Matplotlib** and **Seaborn**:
1. Overall survival count
2. Survival rate by gender
3. Survival rate by passenger class
4. Age distribution
5. Fare distribution by class (boxplot)
6. Survival rate heatmap (class × gender)
7. Correlation heatmap of numeric variables
8. Survival rate by family size
9. Combined 2×2 summary dashboard

**Run it:**
```bash
python data_visualization.py
```

## 🔑 Key Insights
1. Women had a much higher survival rate (74.2%) than men (18.9%).
2. First-class passengers survived at 63.0% vs only 24.2% for third class.
3. `age` has ~20% missing values and needs imputation before modeling.
4. `deck` is ~77% missing — too sparse to be reliably useful.
5. Fare is right-skewed, with clear outliers among first-class passengers.
6. Passengers traveling alone had a lower survival rate (30.4%) than those with family (50.6%).

## 🛠 Tools Used
- Python
- Pandas
- Seaborn
- Matplotlib

## 📌 Note
This project was completed as part of the **CodeAlpha Data Analytics Internship**.
