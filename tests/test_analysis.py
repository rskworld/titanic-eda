"""
Test cases for the Titanic EDA analysis module.
"""

import os
import sys
import unittest
import pandas as pd
import numpy as np
from pathlib import Path

# Add src directory to path
sys.path.append(str(Path(__file__).parent.parent / 'src'))

# Import the modules to test
from analysis import TitanicAnalysis
import data_processing as dp
import visualization as vis

class TestTitanicAnalysis(unittest.TestCase):
    """Test cases for the TitanicAnalysis class."""
    
    @classmethod
    def setUpClass(cls):
        """Set up test fixtures before any tests are run."""
        # Initialize the analysis class
        cls.analysis = TitanicAnalysis(force_download=True)
        
        # Load and preprocess the data
        cls.analysis.load_and_preprocess()
    
    def test_load_and_preprocess(self):
        """Test that data is loaded and preprocessed correctly."""
        # Check that DataFrame is not empty
        self.assertIsNotNone(self.analysis.df)
        self.assertGreater(len(self.analysis.df), 0)
        
        # Check that required columns exist
        expected_columns = [
            'Survived', 'Pclass', 'Sex', 'Age', 'SibSp', 'Parch', 'Fare', 
            'Embarked', 'Title', 'FamilySize', 'IsAlone', 'AgeGroup'
        ]
        for col in expected_columns:
            self.assertIn(col, self.analysis.df.columns)
        
        # Check that there are no missing values in critical columns
        self.assertFalse(self.analysis.df['Age'].isna().any())
        self.assertFalse(self.analysis.df['Embarked'].isna().any())
        self.assertFalse(self.analysis.df['Fare'].isna().any())
    
    def test_analyze_survival_rates(self):
        """Test survival rate analysis."""
        # Run the analysis
        survival_rates = self.analysis.analyze_survival_rates()
        
        # Check that results are returned
        self.assertIsInstance(survival_rates, dict)
        self.assertIn('overall_survival', survival_rates)
        self.assertIn('by_sex', survival_rates)
        self.assertIn('by_pclass', survival_rates)
        
        # Check that survival rates are between 0 and 1
        self.assertGreaterEqual(survival_rates['overall_survival'], 0)
        self.assertLessEqual(survival_rates['overall_survival'], 1)
        
        # Check that female survival rate is higher than male (known pattern in Titanic data)
        self.assertGreater(
            survival_rates['by_sex'].get(1, 0),  # Female
            survival_rates['by_sex'].get(0, 1)    # Male
        )
    
    def test_analyze_correlations(self):
        """Test correlation analysis."""
        # Run the analysis
        correlations = self.analysis.analyze_correlations()
        
        # Check that results are returned
        self.assertIsInstance(correlations, pd.Series)
        self.assertGreater(len(correlations), 0)
        
        # Check that correlation values are between -1 and 1
        self.assertTrue(all((-1 <= correlations) & (correlations <= 1)))
        
        # Check that Pclass has a negative correlation with survival (higher class = higher survival)
        self.assertLess(correlations.get('Pclass', 0), 0)
    
    def test_generate_visualizations(self):
        """Test visualization generation."""
        # Run the visualization
        self.analysis.generate_visualizations()
        
        # Check that plot directory exists and has files
        self.assertTrue(os.path.exists(vis.PLOTS_DIR))
        plot_files = os.listdir(vis.PLOTS_DIR)
        self.assertGreater(len(plot_files), 0)
        
        # Check that common plot files exist
        expected_plots = [
            'survival_by_sex.png',
            'survival_by_pclass.png',
            'age_distribution.png',
            'correlation_heatmap.png'
        ]
        
        for plot in expected_plots:
            self.assertIn(plot, plot_files)
    
    def test_generate_report(self):
        """Test report generation."""
        # Run analyses first
        self.analysis.analyze_survival_rates()
        self.analysis.analyze_correlations()
        
        # Generate the report
        report_path = self.analysis.generate_report()
        
        # Check that report file exists
        self.assertTrue(os.path.exists(report_path))
        self.assertGreater(os.path.getsize(report_path), 0)
        
        # Check that report contains expected content
        with open(report_path, 'r', encoding='utf-8') as f:
            content = f.read()
            
        self.assertIn('Titanic Dataset - Exploratory Data Analysis', content)
        self.assertIn('Dataset Overview', content)
        self.assertIn('Key Findings', content)
        self.assertIn('Visualizations', content)


class TestDataProcessing(unittest.TestCase):
    """Test cases for the data processing module."""
    
    def test_load_data(self):
        """Test loading the Titanic dataset."""
        df, _ = dp.load_data()
        
        # Check that DataFrame is not empty
        self.assertIsNotNone(df)
        self.assertGreater(len(df), 0)
        
        # Check that required columns exist
        expected_columns = [
            'PassengerId', 'Survived', 'Pclass', 'Name', 'Sex', 'Age', 'SibSp',
            'Parch', 'Ticket', 'Fare', 'Cabin', 'Embarked'
        ]
        for col in expected_columns:
            self.assertIn(col, df.columns)
    
    def test_preprocess_data(self):
        """Test data preprocessing."""
        # Load raw data
        df, _ = dp.load_data()
        
        # Preprocess the data
        df_processed, _ = dp.preprocess_data(df)
        
        # Check that new features are created
        self.assertIn('Title', df_processed.columns)
        self.assertIn('FamilySize', df_processed.columns)
        self.assertIn('IsAlone', df_processed.columns)
        self.assertIn('AgeGroup', df_processed.columns)
        
        # Check that missing values are handled
        self.assertFalse(df_processed['Age'].isna().any())
        self.assertFalse(df_processed['Embarked'].isna().any())
        self.assertFalse(df_processed['Fare'].isna().any())
        
        # Check that categorical variables are encoded
        self.assertTrue(all(df_processed['Sex'].isin([0, 1])))  # 0 for male, 1 for female
        self.assertTrue(all(df_processed['Embarked'].isin([0, 1, 2])))  # Encoded categories


class TestVisualization(unittest.TestCase):
    """Test cases for the visualization module."""
    
    @classmethod
    def setUpClass(cls):
        """Set up test fixtures before any tests are run."""
        # Load and preprocess data
        df, _ = dp.get_processed_data()
        cls.df = df
    
    def test_plot_survival_by_feature(self):
        """Test survival by feature plotting."""
        # Test with different features
        for feature in ['Sex', 'Pclass', 'Embarked', 'IsAlone']:
            # This should not raise any exceptions
            vis.plot_survival_by_feature(self.df, feature)
            
            # Check that the plot file was created
            plot_path = os.path.join(vis.PLOTS_DIR, f'survival_by_{feature.lower()}.png')
            self.assertTrue(os.path.exists(plot_path))
    
    def test_plot_age_distribution(self):
        """Test age distribution plotting."""
        # This should not raise any exceptions
        vis.plot_age_distribution(self.df)
        
        # Check that the plot file was created
        plot_path = os.path.join(vis.PLOTS_DIR, 'age_distribution.png')
        self.assertTrue(os.path.exists(plot_path))
    
    def test_plot_correlation_heatmap(self):
        """Test correlation heatmap plotting."""
        # This should not raise any exceptions
        vis.plot_correlation_heatmap(self.df)
        
        # Check that the plot file was created
        plot_path = os.path.join(vis.PLOTS_DIR, 'correlation_heatmap.png')
        self.assertTrue(os.path.exists(plot_path))
    
    def test_generate_all_plots(self):
        """Test generation of all plots."""
        # Clear any existing plots
        for f in os.listdir(vis.PLOTS_DIR):
            os.remove(os.path.join(vis.PLOTS_DIR, f))
        
        # Generate all plots
        vis.generate_all_plots(self.df)
        
        # Check that plot files were created
        expected_plots = [
            'survival_by_sex.png',
            'survival_by_pclass.png',
            'survival_by_embarked.png',
            'survival_by_isalone.png',
            'age_distribution.png',
            'correlation_heatmap.png'
        ]
        
        for plot in expected_plots:
            plot_path = os.path.join(vis.PLOTS_DIR, plot)
            self.assertTrue(os.path.exists(plot_path), f"Missing plot: {plot}")


if __name__ == '__main__':
    unittest.main()
