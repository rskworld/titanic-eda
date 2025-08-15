"""
Convert Python script to Jupyter Notebook
"""

def create_notebook():
    """Create a Jupyter notebook from the analysis script"""
    import nbformat as nbf
    from nbformat.v4 import new_notebook, new_code_cell, new_markdown_cell
    
    # Create a new notebook
    nb = new_notebook()
    
    # Add title and metadata
    nb.cells.append(new_markdown_cell(
        "# Titanic Dataset - Exploratory Data Analysis\n\n"
        "This notebook performs an exploratory data analysis on the Titanic dataset.\n\n"
        "**Created by:** Molla Samser (help@rskworld.in)\n\n"
        "**Website:** [rskworld.in](https://rskworld.in)"
    ))
    
    # Add imports
    nb.cells.append(new_code_cell(
        "import pandas as pd\n"
        "import numpy as np\n"
        "import matplotlib.pyplot as plt\n"
        "import seaborn as sns\n"
        "import plotly.express as px\n"
        "from sklearn.preprocessing import LabelEncoder\n\n"
        "# Set style for better looking plots\n"
        "plt.style.use('seaborn')\n"
        "sns.set_palette(\"viridis\")"
    ))
    
    # Add data loading section
    nb.cells.append(new_markdown_cell("## 1. Loading the Dataset"))
    nb.cells.append(new_code_cell(
        "# Load the dataset\n"
        "try:\n"
        "    df = pd.read_csv('data/train.csv')\n"
        "except FileNotFoundError:\n"
        "    # If local file not found, try to download it\n"
        "    import os\n"
        "    os.makedirs('data', exist_ok=True)\n"
        "    print(\"Downloading Titanic dataset...\")\n"
        "    url = \"https://web.stanford.edu/class/archive/cs/cs109/cs109.1166/stuff/titanic.csv\"\n"
        "    df = pd.read_csv(url)\n"
        "    df.to_csv('data/train.csv', index=False)\n"
        "    print(\"Dataset downloaded and saved to data/train.csv\")\n\n"
        "# Display basic information\n"
        "print(\"\\n=== Dataset Information ===\")\n"
        "print(f\"Shape of the dataset: {df.shape}\")\n"
        "print(\"\\nFirst 5 rows:\")\n"
        "df.head()"
    ))
    
    # Add data cleaning section
    nb.cells.append(new_markdown_cell("## 2. Data Cleaning"))
    nb.cells.append(new_code_cell(
        "# Check for missing values\n"
        "print(\"\\nMissing values per column:\")\n"
        "print(df.isnull().sum())\n\n"
        "# Fill missing values\n"
        "df['Age'].fillna(df['Age'].median(), inplace=True)\n"
        "df['Embarked'].fillna(df['Embarked'].mode()[0], inplace=True)\n\n"
        "# Verify no more missing values\n"
        "print(\"\\nAfter cleaning - missing values per column:\")\n"
        "print(df.isnull().sum())"
    ))
    
    # Add visualization helper function
    nb.cells.append(new_markdown_cell("## 3. Data Visualization"))
    nb.cells.append(new_code_cell(
        "def plot_survival_rate(feature, title, figsize=(10, 6)):\n"
        "    \"\"\"Helper function to plot survival rate by feature\"\"\"\n"
        "    plt.figure(figsize=figsize)\n"
        "    sns.barplot(x=feature, y='Survived', data=df)\n"
        "    plt.title(f'Survival Rate by {title}')\n"
        "    plt.ylabel('Survival Rate')\n"
        "    plt.xticks(rotation=45)\n"
        "    plt.tight_layout()\n"
        "    plt.savefig(f'plots/survival_by_{feature.lower()}.png')\n"
        "    plt.show()\n\n"
        "# Create necessary directories\n"
        "import os\n"
        "os.makedirs('plots', exist_ok=True)\n"
        "os.makedirs('data', exist_ok=True)"
    ))
    
    # Add visualization sections
    nb.cells.append(new_markdown_cell("### 3.1 Survival Rate by Gender"))
    nb.cells.append(new_code_cell("plot_survival_rate('Sex', 'Gender')"))
    
    nb.cells.append(new_markdown_cell("### 3.2 Survival Rate by Passenger Class"))
    nb.cells.append(new_code_cell("plot_survival_rate('Pclass', 'Passenger Class')"))
    
    nb.cells.append(new_markdown_cell("### 3.3 Age Distribution by Survival"))
    nb.cells.append(new_code_cell(
        "plt.figure(figsize=(12, 6))\n"
        "sns.histplot(data=df, x='Age', hue='Survived', bins=30, kde=True, multiple='stack')\n"
        "plt.title('Age Distribution by Survival')\n"
        "plt.xlabel('Age')\n"
        "plt.ylabel('Count')\n"
        "plt.tight_layout()\n"
        "plt.savefig('plots/age_distribution.png')\n"
        "plt.show()"
    ))
    
    nb.cells.append(new_markdown_cell("### 3.4 Correlation Analysis"))
    nb.cells.append(new_code_cell(
        "plt.figure(figsize=(12, 8))\n"
        "correlation = df.select_dtypes(include=['int64', 'float64']).corr()\n"
        "sns.heatmap(correlation, annot=True, cmap='coolwarm', center=0)\n"
        "plt.title('Correlation Heatmap')\n"
        "plt.tight_layout()\n"
        "plt.savefig('plots/correlation_heatmap.png')\n"
        "plt.show()"
    ))
    
    # Add conclusion and contact section
    nb.cells.append(new_markdown_cell(
        "## 4. Conclusion\n\n"
        "This analysis has provided insights into the factors that influenced survival on the Titanic. "
        "Key findings include:\n"
        "- **Gender** played a significant role in survival rates\n"
        "- **Passenger class** was strongly correlated with survival\n"
        "- **Age** distribution showed interesting patterns in survival rates\n\n"
        "### Contact for Professional Services\n"
        "Need help with your data analysis project? Contact me for professional data science services.\n\n"
        "- **Name:** Molla Samser\n"
        "- **Email:** [help@rskworld.in](mailto:help@rskworld.in)\n"
        "- **Website:** [rskworld.in](https://rskworld.in)\n"
        "- **Phone:** +91 9330539277"
    ))
    
    # Save the notebook
    with open('titanic_eda.ipynb', 'w', encoding='utf-8') as f:
        nbf.write(nb, f)
    
    print("Jupyter notebook created: titanic_eda.ipynb")

if __name__ == "__main__":
    create_notebook()
