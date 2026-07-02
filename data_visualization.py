"""
CodeAlpha Data Analytics Internship
Task 3: Data Visualization
Dataset: Titanic Passenger Dataset

This script creates a set of clear, insight-driven visualizations
saved as PNG files in the 'charts' folder, and one combined dashboard.
"""

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import os

sns.set_theme(style="whitegrid", palette="viridis")
os.makedirs('charts', exist_ok=True)

df = pd.read_csv('titanic.csv')

# ----------------------------------------------------------------------
# 1. Survival Count
# ----------------------------------------------------------------------
plt.figure(figsize=(6, 5))
ax = sns.countplot(data=df, x='survived', hue='survived', palette='viridis', legend=False)
ax.set_xticks([0, 1])
ax.set_xticklabels(['Did Not Survive', 'Survived'])
plt.title('Overall Survival Count', fontsize=14, fontweight='bold')
plt.xlabel('')
plt.ylabel('Number of Passengers')
for p in ax.patches:
    ax.annotate(f'{int(p.get_height())}', (p.get_x() + p.get_width() / 2, p.get_height()),
                ha='center', va='bottom', fontsize=11)
plt.tight_layout()
plt.savefig('charts/01_survival_count.png', dpi=150)
plt.close()

# ----------------------------------------------------------------------
# 2. Survival Rate by Sex
# ----------------------------------------------------------------------
plt.figure(figsize=(6, 5))
ax = sns.barplot(data=df, x='sex', y='survived', hue='sex', palette='mako', legend=False)
plt.title('Survival Rate by Gender', fontsize=14, fontweight='bold')
plt.xlabel('Gender')
plt.ylabel('Survival Rate')
plt.ylim(0, 1)
for p in ax.patches:
    ax.annotate(f'{p.get_height():.1%}', (p.get_x() + p.get_width() / 2, p.get_height()),
                ha='center', va='bottom', fontsize=11)
plt.tight_layout()
plt.savefig('charts/02_survival_by_gender.png', dpi=150)
plt.close()

# ----------------------------------------------------------------------
# 3. Survival Rate by Passenger Class
# ----------------------------------------------------------------------
plt.figure(figsize=(6, 5))
ax = sns.barplot(data=df, x='pclass', y='survived', hue='pclass', palette='crest', legend=False)
plt.title('Survival Rate by Passenger Class', fontsize=14, fontweight='bold')
plt.xlabel('Passenger Class')
plt.ylabel('Survival Rate')
plt.ylim(0, 1)
for p in ax.patches:
    ax.annotate(f'{p.get_height():.1%}', (p.get_x() + p.get_width() / 2, p.get_height()),
                ha='center', va='bottom', fontsize=11)
plt.tight_layout()
plt.savefig('charts/03_survival_by_class.png', dpi=150)
plt.close()

# ----------------------------------------------------------------------
# 4. Age Distribution
# ----------------------------------------------------------------------
plt.figure(figsize=(7, 5))
sns.histplot(df['age'].dropna(), bins=30, kde=True, color='#3b7dd8')
plt.title('Age Distribution of Passengers', fontsize=14, fontweight='bold')
plt.xlabel('Age')
plt.ylabel('Count')
plt.tight_layout()
plt.savefig('charts/04_age_distribution.png', dpi=150)
plt.close()

# ----------------------------------------------------------------------
# 5. Fare Distribution by Class (boxplot)
# ----------------------------------------------------------------------
plt.figure(figsize=(7, 5))
sns.boxplot(data=df, x='pclass', y='fare', hue='pclass', palette='flare', legend=False)
plt.title('Fare Distribution by Passenger Class', fontsize=14, fontweight='bold')
plt.xlabel('Passenger Class')
plt.ylabel('Fare')
plt.tight_layout()
plt.savefig('charts/05_fare_by_class.png', dpi=150)
plt.close()

# ----------------------------------------------------------------------
# 6. Survival Heatmap: Class vs Gender
# ----------------------------------------------------------------------
plt.figure(figsize=(6.5, 5))
pivot = df.pivot_table(index='pclass', columns='sex', values='survived', aggfunc='mean')
sns.heatmap(pivot, annot=True, fmt='.1%', cmap='YlGnBu', cbar_kws={'label': 'Survival Rate'})
plt.title('Survival Rate: Class vs Gender', fontsize=14, fontweight='bold')
plt.xlabel('Gender')
plt.ylabel('Passenger Class')
plt.tight_layout()
plt.savefig('charts/06_survival_heatmap_class_gender.png', dpi=150)
plt.close()

# ----------------------------------------------------------------------
# 7. Correlation Heatmap
# ----------------------------------------------------------------------
plt.figure(figsize=(7, 6))
numeric_df = df[['survived', 'age', 'fare', 'pclass', 'sibsp', 'parch']]
sns.heatmap(numeric_df.corr(), annot=True, cmap='coolwarm', fmt='.2f', center=0)
plt.title('Correlation Matrix of Key Variables', fontsize=14, fontweight='bold')
plt.tight_layout()
plt.savefig('charts/07_correlation_heatmap.png', dpi=150)
plt.close()

# ----------------------------------------------------------------------
# 8. Family Size vs Survival
# ----------------------------------------------------------------------
df['family_size'] = df['sibsp'] + df['parch'] + 1
plt.figure(figsize=(7, 5))
sns.barplot(data=df, x='family_size', y='survived', hue='family_size', palette='viridis', legend=False)
plt.title('Survival Rate by Family Size', fontsize=14, fontweight='bold')
plt.xlabel('Family Size (including self)')
plt.ylabel('Survival Rate')
plt.tight_layout()
plt.savefig('charts/08_survival_by_family_size.png', dpi=150)
plt.close()

# ----------------------------------------------------------------------
# 9. Combined Dashboard (2x2 grid of top insights)
# ----------------------------------------------------------------------
fig, axes = plt.subplots(2, 2, figsize=(13, 10))
fig.suptitle('Titanic Dataset — Key Insights Dashboard', fontsize=16, fontweight='bold')

sns.barplot(data=df, x='sex', y='survived', hue='sex', palette='mako', legend=False, ax=axes[0, 0])
axes[0, 0].set_title('Survival Rate by Gender')
axes[0, 0].set_ylim(0, 1)

sns.barplot(data=df, x='pclass', y='survived', hue='pclass', palette='crest', legend=False, ax=axes[0, 1])
axes[0, 1].set_title('Survival Rate by Class')
axes[0, 1].set_ylim(0, 1)

sns.histplot(df['age'].dropna(), bins=25, kde=True, color='#3b7dd8', ax=axes[1, 0])
axes[1, 0].set_title('Age Distribution')

sns.boxplot(data=df, x='pclass', y='fare', hue='pclass', palette='flare', legend=False, ax=axes[1, 1])
axes[1, 1].set_title('Fare by Class')

plt.tight_layout(rect=[0, 0, 1, 0.96])
plt.savefig('charts/09_dashboard_summary.png', dpi=150)
plt.close()

print("All 9 visualizations saved successfully to the 'charts' folder:")
for f in sorted(os.listdir('charts')):
    print(f" - charts/{f}")
