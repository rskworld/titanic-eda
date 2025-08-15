"""
Titanic Dataset - Exploratory Data Analysis
Created by: Molla Samser (help@rskworld.in)
Website: rskworld.in
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
from sklearn.preprocessing import LabelEncoder

# Set style for better looking plots
plt.style.use('seaborn')
sns.set_palette("viridis")

# Load the dataset
try:
    df = pd.read_csv('data/train.csv')
except FileNotFoundError:
    # If local file not found, try to download it
    import os
    os.makedirs('data', exist_ok=True)
    import urllib.request
    
    print("Downloading Titanic dataset...")
    url = "https://web.stanford.edu/class/archive/cs/cs109/cs109.1166/stuff/titanic.csv"
    df = pd.read_csv(url)
    df.to_csv('data/train.csv', index=False)
    print("Dataset downloaded and saved to data/train.csv")

# Display basic information
print("\n=== Dataset Information ===")
print(f"Shape of the dataset: {df.shape}")
print("\nFirst 5 rows:")
print(df.head())

# Data Cleaning
print("\n=== Data Cleaning ===")
print("\nMissing values per column:")
print(df.isnull().sum())

# Fill missing values
df['Age'].fillna(df['Age'].median(), inplace=True)
df['Embarked'].fillna(df['Embarked'].mode()[0], inplace=True)

def plot_survival_rate(feature, title, figsize=(10, 6)):
    """Helper function to plot survival rate by feature"""
    plt.figure(figsize=figsize)
    sns.barplot(x=feature, y='Survived', data=df)
    plt.title(f'Survival Rate by {title}')
    plt.ylabel('Survival Rate')
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig(f'plots/survival_by_{feature.lower()}.png')
    plt.show()

# Create necessary directories
import os
os.makedirs('plots', exist_ok=True)
os.makedirs('data', exist_ok=True)

# Basic Visualizations
print("\n=== Generating Visualizations ===")

# 1. Survival Rate by Gender
plot_survival_rate('Sex', 'Gender')

# 2. Survival Rate by Passenger Class
plot_survival_rate('Pclass', 'Passenger Class')

# 3. Age Distribution by Survival
plt.figure(figsize=(12, 6))
sns.histplot(data=df, x='Age', hue='Survived', bins=30, kde=True, multiple='stack')
plt.title('Age Distribution by Survival')
plt.xlabel('Age')
plt.ylabel('Count')
plt.tight_layout()
plt.savefig('plots/age_distribution.png')
plt.show()

# 4. Correlation Heatmap
plt.figure(figsize=(12, 8))
correlation = df.select_dtypes(include=['int64', 'float64']).corr()
sns.heatmap(correlation, annot=True, cmap='coolwarm', center=0)
plt.title('Correlation Heatmap')
plt.tight_layout()
plt.savefig('plots/correlation_heatmap.png')
plt.show()

print("\n=== Analysis Complete ===")
print("Visualizations have been saved to the 'plots' directory.")

# Save the processed data
df.to_csv('data/processed_titanic.csv', index=False)
print("\nProcessed data saved to 'data/processed_titanic.csv'")

# Create a simple HTML report
html_report = """
<!DOCTYPE html>
<html>
<head>
    <title>Titanic EDA Report</title>
    <style>
        body { font-family: Arial, sans-serif; line-height: 1.6; max-width: 1200px; margin: 0 auto; padding: 20px; }
        h1, h2 { color: #2c3e50; }
        .container { display: flex; flex-wrap: wrap; gap: 20px; }
        .plot { flex: 1 1 45%; min-width: 300px; }
        .plot img { max-width: 100%; height: auto; border: 1px solid #ddd; }
        .contact { background: #f8f9fa; padding: 20px; border-radius: 5px; margin-top: 30px; }
    </style>
</head>
<body>
    <h1>Titanic Dataset - Exploratory Data Analysis</h1>
    <p>This report presents key findings from the Titanic dataset analysis.</p>
    
    <h2>Key Visualizations</h2>
    <div class="container">
        <div class="plot">
            <h3>Survival Rate by Gender</h3>
            <img src="plots/survival_by_sex.png" alt="Survival by Gender">
        </div>
        <div class="plot">
            <h3>Survival Rate by Passenger Class</h3>
            <img src="plots/survival_by_pclass.png" alt="Survival by Class">
        </div>
        <div class="plot">
            <h3>Age Distribution by Survival</h3>
            <img src="plots/age_distribution.png" alt="Age Distribution">
        </div>
        <div class="plot">
            <h3>Correlation Heatmap</h3>
            <img src="plots/correlation_heatmap.png" alt="Correlation Heatmap">
        </div>
    </div>

    <div class="contact">
        <h2>Contact for Paid Services</h2>
        <p>Need help with your data analysis project? Contact me for professional data science services.</p>
        <p><strong>Name:</strong> Molla Samser</p>
        <p><strong>Email:</strong> <a href="mailto:help@rskworld.in">help@rskworld.in</a></p>
        <p><strong>Website:</strong> <a href="https://rskworld.in" target="_blank">rskworld.in</a></p>
        <p><strong>Phone:</strong> +91 9330539277</p>
    </div>
</body>
</html>
"""

with open('titanic_eda_report.html', 'w') as f:
    f.write(html_report)

print("\nHTML report generated: titanic_eda_report.html")
