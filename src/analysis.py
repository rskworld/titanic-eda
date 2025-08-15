"""
Analysis Module for Titanic EDA

This module contains the main analysis pipeline for the Titanic dataset.
"""

import os
import pandas as pd
from typing import Dict, Any, Tuple
import json
from pathlib import Path

# Import local modules
from . import data_processing as dp
from . import visualization as vis

# Constants
REPORTS_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'reports')
os.makedirs(REPORTS_DIR, exist_ok=True)

class TitanicAnalysis:
    """Main class for performing Titanic dataset analysis."""
    
    def __init__(self, force_download: bool = False):
        """Initialize the Titanic analysis.
        
        Args:
            force_download: If True, force download the dataset even if it exists
        """
        self.force_download = force_download
        self.df = None
        self.metadata = {}
        self.analysis_results = {}
    
    def load_and_preprocess(self) -> None:
        """Load and preprocess the Titanic dataset."""
        print("Loading and preprocessing data...")
        self.df, self.metadata = dp.get_processed_data(force_download=self.force_download)
        print(f"Loaded dataset with {len(self.df)} samples and {len(self.df.columns)} features")
    
    def analyze_survival_rates(self) -> Dict[str, float]:
        """Calculate survival rates by different features.
        
        Returns:
            Dict containing survival rates by different features
        """
        if self.df is None:
            raise ValueError("Data not loaded. Call load_and_preprocess() first.")
        
        print("\nAnalyzing survival rates...")
        
        results = {
            'overall_survival': self.df['Survived'].mean(),
            'by_sex': self.df.groupby('Sex')['Survived'].mean().to_dict(),
            'by_pclass': self.df.groupby('Pclass')['Survived'].mean().to_dict(),
            'by_embarked': self.df.groupby('Embarked')['Survived'].mean().to_dict(),
            'by_is_alone': self.df.groupby('IsAlone')['Survived'].mean().to_dict()
        }
        
        # Print summary
        print(f"Overall survival rate: {results['overall_survival']:.2%}")
        print("\nSurvival by gender:")
        for sex, rate in results['by_sex'].items():
            print(f"  - {sex}: {rate:.2%}")
            
        print("\nSurvival by passenger class:")
        for pclass, rate in sorted(results['by_pclass'].items()):
            print(f"  - Class {pclass}: {rate:.2%}")
        
        self.analysis_results['survival_rates'] = results
        return results
    
    def analyze_correlations(self) -> pd.DataFrame:
        """Analyze correlations between features and survival.
        
        Returns:
            DataFrame containing correlation values
        """
        if self.df is None:
            raise ValueError("Data not loaded. Call load_and_preprocess() first.")
        
        print("\nAnalyzing feature correlations...")
        
        # Calculate correlations with survival
        corr_with_survival = self.df.corr()['Survived'].sort_values(ascending=False)
        
        # Print top correlations
        print("\nTop positive correlations with survival:")
        for feature, corr in corr_with_survival[1:6].items():
            print(f"  - {feature}: {corr:.3f}")
            
        print("\nTop negative correlations with survival:")
        for feature, corr in corr_with_survival[-5:].sort_values().items():
            print(f"  - {feature}: {corr:.3f}")
        
        self.analysis_results['correlations'] = corr_with_survival.to_dict()
        return corr_with_survival
    
    def generate_visualizations(self) -> None:
        """Generate all visualizations for the analysis."""
        if self.df is None:
            raise ValueError("Data not loaded. Call load_and_preprocess() first.")
        
        print("\nGenerating visualizations...")
        vis.generate_all_plots(self.df)
    
    def generate_report(self) -> str:
        """Generate an HTML report of the analysis.
        
        Returns:
            Path to the generated HTML report
        """
        if not self.analysis_results:
            raise ValueError("No analysis results available. Run analysis methods first.")
        
        print("\nGenerating HTML report...")
        
        # Create reports directory if it doesn't exist
        os.makedirs(REPORTS_DIR, exist_ok=True)
        
        # Prepare data for the report
        report_data = {
            'metadata': self.metadata,
            'analysis': self.analysis_results,
            'plots_dir': os.path.relpath(vis.PLOTS_DIR, REPORTS_DIR)
        }
        
        # Generate HTML report
        report_path = os.path.join(REPORTS_DIR, 'titanic_eda_report.html')
        
        html_content = f"""
        <!DOCTYPE html>
        <html>
        <head>
            <title>Titanic EDA Report</title>
            <style>
                body {{ 
                    font-family: Arial, sans-serif; 
                    line-height: 1.6; 
                    max-width: 1200px; 
                    margin: 0 auto; 
                    padding: 20px;
                    color: #333;
                }}
                h1, h2, h3 {{ 
                    color: #2c3e50; 
                    margin-top: 30px;
                }}
                .container {{ 
                    display: flex; 
                    flex-wrap: wrap; 
                    gap: 20px; 
                    margin: 20px 0;
                }}
                .plot {{ 
                    flex: 1 1 45%; 
                    min-width: 300px; 
                    border: 1px solid #ddd;
                    padding: 15px;
                    border-radius: 5px;
                    background: #fff;
                    box-shadow: 0 2px 4px rgba(0,0,0,0.1);
                }}
                .plot img {{ 
                    max-width: 100%; 
                    height: auto; 
                    display: block;
                    margin: 0 auto;
                }}
                .summary-card {{
                    background: #f8f9fa;
                    border-left: 4px solid #3498db;
                    padding: 15px;
                    margin: 20px 0;
                    border-radius: 0 5px 5px 0;
                }}
                .highlight {{ color: #e74c3c; font-weight: bold; }}
                .contact-info {{
                    background: #2c3e50;
                    color: white;
                    padding: 20px;
                    border-radius: 5px;
                    margin-top: 30px;
                }}
                .contact-info a {{ color: #3498db; text-decoration: none; }}
                .contact-info a:hover {{ text-decoration: underline; }}
            </style>
        </head>
        <body>
            <h1>Titanic Dataset - Exploratory Data Analysis</h1>
            <p>This report presents the findings from the analysis of the Titanic dataset.</p>
            
            <h2>1. Dataset Overview</h2>
            <div class="summary-card">
                <p>Total passengers: <span class="highlight">{metadata[num_samples]:,}</span></p>
                <p>Number of features: <span class="highlight">{metadata[num_features]}</span></p>
                <p>Overall survival rate: <span class="highlight">{metadata[survival_rate]:.2%}</span></p>
            </div>
            
            <h2>2. Key Findings</h2>
            <h3>Survival Rates</h3>
            <ul>
                <li>Female survival rate: <span class="highlight">{analysis[survival_rates][by_sex][1]:.2%}</span></li>
                <li>Male survival rate: <span class="highlight">{analysis[survival_rates][by_sex][0]:.2%}</span></li>
                <li>1st class survival rate: <span class="highlight">{analysis[survival_rates][by_pclass][1]:.2%}</span></li>
                <li>3rd class survival rate: <span class="highlight">{analysis[survival_rates][by_pclass][3]:.2%}</span></li>
            </ul>
            
            <h3>Top Correlations with Survival</h3>
            <ul>
        """.format(**report_data)
        
        # Add top correlations
        corr_items = sorted(
            report_data['analysis']['correlations'].items(),
            key=lambda x: abs(x[1]),
            reverse=True
        )[:5]
        
        for feature, corr in corr_items:
            if feature != 'Survived':
                html_content += f"""
                <li>{feature}: {corr:.3f} {"(positive)" if corr > 0 else "(negative)"}</li>
                """
        
        html_content += """
            </ul>
            
            <h2>3. Visualizations</h2>
            <div class="container">
                <div class="plot">
                    <h3>Survival by Gender</h3>
                    <img src="../plots/survival_by_sex.png" alt="Survival by Gender">
                </div>
                <div class="plot">
                    <h3>Survival by Passenger Class</h3>
                    <img src="../plots/survival_by_pclass.png" alt="Survival by Passenger Class">
                </div>
                <div class="plot">
                    <h3>Age Distribution</h3>
                    <img src="../plots/age_distribution.png" alt="Age Distribution">
                </div>
                <div class="plot">
                    <h3>Feature Correlations</h3>
                    <img src="../plots/correlation_heatmap.png" alt="Correlation Heatmap">
                </div>
            </div>
            
            <div class="contact-info">
                <h3>Professional Services</h3>
                <p>Need help with your data analysis project? Contact me for professional data science services.</p>
                <p><strong>Name:</strong> Molla Samser</p>
                <p><strong>Email:</strong> <a href="mailto:help@rskworld.in">help@rskworld.in</a></p>
                <p><strong>Website:</strong> <a href="https://rskworld.in" target="_blank">rskworld.in</a></p>
                <p><strong>Phone:</strong> +91 9330539277</p>
            </div>
            
            <footer style="margin-top: 50px; text-align: center; color: #7f8c8d; font-size: 0.9em;">
                <p>Report generated on {date} by Titanic EDA Tool</p>
                <p>&copy; {year} RSK World. All rights reserved.</p>
            </footer>
        </body>
        </html>
        """.format(
            date=pd.Timestamp.now().strftime('%Y-%m-%d %H:%M:%S'),
            year=pd.Timestamp.now().year
        )
        
        # Write the HTML file
        with open(report_path, 'w', encoding='utf-8') as f:
            f.write(html_content)
        
        print(f"Report generated: {report_path}")
        return report_path

def run_analysis(force_download: bool = False) -> None:
    """Run the complete Titanic analysis pipeline.
    
    Args:
        force_download: If True, force download the dataset even if it exists
    """
    print("=" * 60)
    print("Titanic Dataset - Exploratory Data Analysis")
    print("=" * 60)
    
    # Initialize and run analysis
    analysis = TitanicAnalysis(force_download=force_download)
    
    try:
        # Load and preprocess data
        analysis.load_and_preprocess()
        
        # Perform analyses
        analysis.analyze_survival_rates()
        analysis.analyze_correlations()
        
        # Generate visualizations
        analysis.generate_visualizations()
        
        # Generate report
        report_path = analysis.generate_report()
        
        print("\n" + "=" * 60)
        print("Analysis completed successfully!")
        print(f"Report generated: {os.path.abspath(report_path)}")
        print("=" * 60)
        
    except Exception as e:
        print(f"\nError during analysis: {str(e)}")
        raise

if __name__ == "__main__":
    run_analysis()
