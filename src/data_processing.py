"""
Data Processing Module for Titanic EDA

This module contains functions for loading, cleaning, and preprocessing the Titanic dataset.
"""

import os
import pandas as pd
import numpy as np
from typing import Tuple, Dict, Any

# Constants
DATA_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'data')
RAW_DATA_PATH = os.path.join(DATA_DIR, 'raw', 'titanic.csv')
PROCESSED_DATA_PATH = os.path.join(DATA_DIR, 'processed', 'titanic_processed.csv')

def load_data(url: str = None, force_download: bool = False) -> pd.DataFrame:
    """
    Load the Titanic dataset from local storage or download it if not found.
    
    Args:
        url: URL to download the dataset from if not found locally
        force_download: If True, force download the dataset even if it exists
        
    Returns:
        pd.DataFrame: Loaded Titanic dataset
    """
    os.makedirs(os.path.dirname(RAW_DATA_PATH), exist_ok=True)
    
    if force_download or not os.path.exists(RAW_DATA_PATH):
        if url is None:
            url = "https://web.stanford.edu/class/archive/cs/cs109/cs109.1166/stuff/titanic.csv"
        
        print("Downloading Titanic dataset...")
        df = pd.read_csv(url)
        df.to_csv(RAW_DATA_PATH, index=False)
        print(f"Dataset downloaded and saved to {RAW_DATA_PATH}")
    else:
        df = pd.read_csv(RAW_DATA_PATH)
        
    return df

def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    """
    Clean and preprocess the Titanic dataset.
    
    Args:
        df: Raw Titanic dataset
        
    Returns:
        pd.DataFrame: Cleaned dataset
    """
    # Make a copy to avoid modifying the original
    df_clean = df.copy()
    
    # Handle missing values
    df_clean['Age'].fillna(df_clean['Age'].median(), inplace=True)
    df_clean['Fare'].fillna(df_clean['Fare'].median(), inplace=True)
    df_clean['Embarked'].fillna(df_clean['Embarked'].mode()[0], inplace=True)
    
    # Create new features
    df_clean['FamilySize'] = df_clean['SibSp'] + df_clean['Parch'] + 1
    df_clean['IsAlone'] = (df_clean['FamilySize'] == 1).astype(int)
    
    # Extract title from name
    df_clean['Title'] = df_clean['Name'].str.extract(' ([A-Za-z]+)\.', expand=False)
    df_clean['Title'] = df_clean['Title'].replace(['Lady', 'Countess','Capt', 'Col', 'Don', 'Dr', 'Major', 'Rev', 'Sir', 'Jonkheer', 'Dona'], 'Rare')
    df_clean['Title'] = df_clean['Title'].replace('Mlle', 'Miss')
    df_clean['Title'] = df_clean['Title'].replace('Ms', 'Miss')
    df_clean['Title'] = df_clean['Title'].replace('Mme', 'Mrs')
    
    # Convert categorical variables to numerical
    title_mapping = {"Mr": 1, "Miss": 2, "Mrs": 3, "Master": 4, "Rare": 5}
    df_clean['Title'] = df_clean['Title'].map(title_mapping)
    df_clean['Title'] = df_clean['Title'].fillna(0)
    
    df_clean['Sex'] = df_clean['Sex'].map({'female': 1, 'male': 0}).astype(int)
    
    # One-hot encode Embarked
    embarked_dummies = pd.get_dummies(df_clean['Embarked'], prefix='Embarked', drop_first=True)
    df_clean = pd.concat([df_clean, embarked_dummies], axis=1)
    
    # Drop unnecessary columns
    columns_to_drop = ['Name', 'Ticket', 'Cabin', 'Embarked', 'PassengerId']
    df_clean.drop(columns=columns_to_drop, inplace=True, errors='ignore')
    
    return df_clean

def get_processed_data(force_download: bool = False) -> Tuple[pd.DataFrame, Dict[str, Any]]:
    """
    Get the processed Titanic dataset, loading from cache or processing if needed.
    
    Args:
        force_download: If True, force download the raw data
        
    Returns:
        tuple: (processed DataFrame, metadata dictionary)
    """
    os.makedirs(os.path.dirname(PROCESSED_DATA_PATH), exist_ok=True)
    
    # Load and process data if processed file doesn't exist
    if not os.path.exists(PROCESSED_DATA_PATH) or force_download:
        df = load_data(force_download=force_download)
        df_processed = clean_data(df)
        df_processed.to_csv(PROCESSED_DATA_PATH, index=False)
    else:
        df_processed = pd.read_csv(PROCESSED_DATA_PATH)
    
    # Prepare metadata
    metadata = {
        'num_samples': len(df_processed),
        'num_features': df_processed.shape[1],
        'survival_rate': df_processed['Survived'].mean(),
        'features': list(df_processed.columns),
        'data_path': PROCESSED_DATA_PATH
    }
    
    return df_processed, metadata
