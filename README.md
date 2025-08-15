# Titanic Dataset - Exploratory Data Analysis

![Titanic](titanic-eda.png)

## Project Overview
This project performs a comprehensive Exploratory Data Analysis (EDA) on the famous Titanic dataset, investigating survival patterns and passenger demographics using various statistical and visualization techniques. The analysis includes data cleaning, feature engineering, and interactive visualizations to uncover insights from the dataset.

## Key Features

### Data Analysis & Visualization
- **Comprehensive Data Cleaning**: Handle missing values, outliers, and data inconsistencies
- **Interactive Visualizations**: Dynamic plots using Plotly for better data exploration
- **Statistical Analysis**: Detailed statistical summaries and correlation analysis
- **Feature Engineering**: Create new features to enhance analysis
- **Survival Analysis**: In-depth examination of factors affecting survival rates

### Technical Features
- **Automated Data Download**: Automatically fetches the dataset if not present locally
- **Multiple Output Formats**: Generates HTML reports, Jupyter notebooks, and raw data exports
- **Modular Code**: Well-structured, reusable functions for analysis
- **Responsive Design**: Visualizations adapt to different screen sizes
- **Command-line Interface**: Easy-to-use CLI for running the analysis

### Project Management
- **Complete Documentation**: Detailed docstrings and comments
- **Requirements Management**: Easy dependency installation
- **Cross-platform**: Works on Windows, macOS, and Linux
- **Version Control Ready**: .gitignore included

## Project Structure

```
titanic-eda/
│
├── data/                          # Data directory
│   ├── raw/                       # Raw dataset (auto-downloaded)
│   └── processed/                 # Processed and cleaned data
│
├── plots/                         # Generated visualizations
│   ├── survival_by_sex.png        # Survival rate by gender
│   ├── survival_by_pclass.png     # Survival rate by passenger class
│   ├── age_distribution.png       # Age distribution analysis
│   └── correlation_heatmap.png    # Feature correlation matrix
│
├── notebooks/                     # Jupyter notebooks
│   └── titanic_eda.ipynb          # Main analysis notebook
│
├── reports/                       # Generated reports
│   └── titanic_eda_report.html    # Interactive HTML report
│
├── src/                           # Source code
│   ├── __init__.py
│   ├── data_processing.py        # Data cleaning and preprocessing
│   ├── visualization.py          # Plotting functions
│   ├── analysis.py               # Statistical analysis
│   └── utils.py                  # Utility functions
│
├── tests/                         # Test files
│   └── test_analysis.py
│
├── .gitignore                     # Git ignore file
├── requirements.txt               # Project dependencies
├── setup.py                      # Setup script
├── run_analysis.py               # Main analysis script
└── README.md                     # This file
```

## Installation

1. **Clone the repository**:
   ```bash
   git clone https://github.com/rskworld/titanic-eda.git
   cd titanic-eda
   ```

2. **Set up a virtual environment (recommended)**:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the setup script**:
   ```bash
   python setup.py
   ```

## Usage

### Quick Start
Run the complete analysis pipeline:
```bash
python run_analysis.py
```

### Jupyter Notebook
To explore the analysis interactively:
```bash
jupyter notebook notebooks/titanic_eda.ipynb
```

### Generate Report Only
To generate just the HTML report:
```bash
python -c "from src.analysis import generate_report; generate_report()"
```

## Analysis Highlights

1. **Survival Rates**
   - Overall survival rate
   - Survival by gender and class
   - Age group analysis

2. **Demographic Analysis**
   - Passenger class distribution
   - Age and gender distribution
   - Family size analysis

3. **Feature Correlations**
   - Correlation heatmap
   - Pair plots
   - Feature importance

## Advanced Features

- **Interactive Plots**: Hover tooltips for detailed information
- **Export Capabilities**: Save visualizations in multiple formats (PNG, PDF, SVG)
- **Custom Styling**: Consistent and professional plot styling
- **Performance Metrics**: Model evaluation metrics for predictive analysis

## Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a new branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Professional Services

Need help with your data analysis project? Contact me for professional data science services:

- **Name:** Molla Samser
- **Email:** [help@rskworld.in](mailto:help@rskworld.in)
- **Website:** [rskworld.in](https://rskworld.in)
- **Phone:** +91 9330539277

## Resources

- [Titanic Dataset Documentation](https://www.kaggle.com/c/titanic/data)
- [Pandas Documentation](https://pandas.pydata.org/docs/)
- [Matplotlib Documentation](https://matplotlib.org/stable/contents.html)
- [Seaborn Documentation](https://seaborn.pydata.org/)

---

<div align="center">
  <p>Made with ❤️ by <a href="https://rskworld.in">Molla Samser</a></p>
  <p>For business inquiries: help@rskworld.in</p>
</div>
