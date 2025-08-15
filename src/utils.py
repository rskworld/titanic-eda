"""
Utility Functions for Titanic EDA

This module contains utility functions used throughout the Titanic EDA project.
"""

import os
import json
import pandas as pd
from typing import Any, Dict, List, Optional, Union
import numpy as np
from pathlib import Path


def ensure_directory_exists(directory: Union[str, Path]) -> None:
    """Ensure that a directory exists, creating it if necessary.
    
    Args:
        directory: Path to the directory
    """
    if isinstance(directory, str):
        directory = Path(directory)
    directory.mkdir(parents=True, exist_ok=True)


def save_to_json(data: Any, filepath: Union[str, Path], indent: int = 4) -> None:
    """Save data to a JSON file.
    
    Args:
        data: Data to save (must be JSON-serializable)
        filepath: Path to save the JSON file
        indent: Indentation level for pretty-printing
    """
    with open(filepath, 'w') as f:
        json.dump(data, f, indent=indent, default=str)


def load_json(filepath: Union[str, Path]) -> Any:
    """Load data from a JSON file.
    
    Args:
        filepath: Path to the JSON file
        
    Returns:
        The loaded data
    """
    with open(filepath, 'r') as f:
        return json.load(f)


def describe_categorical(df: pd.DataFrame, columns: Optional[List[str]] = None) -> pd.DataFrame:
    """Generate descriptive statistics for categorical columns.
    
    Args:
        df: Input DataFrame
        columns: List of columns to describe (if None, all object/category columns)
        
    Returns:
        DataFrame with descriptive statistics
    """
    if columns is None:
        columns = df.select_dtypes(include=['object', 'category']).columns.tolist()
    
    stats = []
    for col in columns:
        if col in df.columns:
            value_counts = df[col].value_counts()
            value_counts_pct = df[col].value_counts(normalize=True) * 100
            
            stats.append({
                'column': col,
                'unique': df[col].nunique(),
                'top': value_counts.index[0],
                'freq': value_counts.iloc[0],
                'freq_pct': f"{value_counts_pct.iloc[0]:.1f}%",
                'missing': df[col].isna().sum(),
                'missing_pct': f"{(df[col].isna().mean() * 100):.1f}%"
            })
    
    return pd.DataFrame(stats)


def describe_numerical(df: pd.DataFrame, columns: Optional[List[str]] = None) -> pd.DataFrame:
    """Generate descriptive statistics for numerical columns.
    
    Args:
        df: Input DataFrame
        columns: List of columns to describe (if None, all numeric columns)
        
    Returns:
        DataFrame with descriptive statistics
    """
    if columns is None:
        columns = df.select_dtypes(include=['int64', 'float64']).columns.tolist()
    
    stats = []
    for col in columns:
        if col in df.columns:
            stats.append({
                'column': col,
                'dtype': str(df[col].dtype),
                'count': int(df[col].count()),
                'mean': float(df[col].mean()),
                'std': float(df[col].std()),
                'min': float(df[col].min()),
                '25%': float(df[col].quantile(0.25)),
                '50%': float(df[col].median()),
                '75%': float(df[col].quantile(0.75)),
                'max': float(df[col].max()),
                'missing': int(df[col].isna().sum()),
                'missing_pct': f"{(df[col].isna().mean() * 100):.1f}%",
                'zeros': int((df[col] == 0).sum()),
                'zeros_pct': f"{((df[col] == 0).mean() * 100):.1f}%"
            })
    
    return pd.DataFrame(stats)


def detect_outliers(df: pd.DataFrame, column: str, method: str = 'iqr', threshold: float = 1.5) -> pd.Series:
    """Detect outliers in a numerical column.
    
    Args:
        df: Input DataFrame
        column: Name of the column to check for outliers
        method: Method to detect outliers ('iqr' or 'zscore')
        threshold: Threshold for outlier detection
        
    Returns:
        Boolean Series indicating outliers (True = outlier)
    """
    if method == 'iqr':
        # IQR method
        Q1 = df[column].quantile(0.25)
        Q3 = df[column].quantile(0.75)
        IQR = Q3 - Q1
        lower_bound = Q1 - threshold * IQR
        upper_bound = Q3 + threshold * IQR
        return (df[column] < lower_bound) | (df[column] > upper_bound)
    
    elif method == 'zscore':
        # Z-score method
        z_scores = (df[column] - df[column].mean()) / df[column].std()
        return np.abs(z_scores) > threshold
    
    else:
        raise ValueError(f"Unknown method: {method}. Use 'iqr' or 'zscore'.")


def get_memory_usage(df: pd.DataFrame) -> str:
    """Get memory usage of a DataFrame in a human-readable format.
    
    Args:
        df: Input DataFrame
        
    Returns:
        String with memory usage information
    """
    memory = df.memory_usage(deep=True).sum()
    
    for unit in ['B', 'KB', 'MB', 'GB']:
        if memory < 1024 or unit == 'GB':
            return f"{memory:.2f} {unit}"
        memory /= 1024
    
    return f"{memory:.2f} TB"  # Shouldn't reach here for most datasets


def print_divider(title: str = "", length: int = 80, char: str = "=") -> None:
    """Print a formatted divider with an optional title.
    
    Args:
        title: Title to include in the divider
        length: Total length of the divider
        char: Character to use for the divider
    """
    if title:
        title = f" {title} "
        if len(title) < length:
            # Center the title
            padding = (length - len(title)) // 2
            title = title.center(len(title) + 2 * padding, char)
        print(f"\n{title}")
    else:
        print(f"\n{char * length}")


def print_section(title: str, level: int = 1) -> None:
    """Print a formatted section header.
    
    Args:
        title: Section title
        level: Header level (1-3)
    """
    if level == 1:
        print(f"\n{'=' * 60}")
        print(f"{title.upper()}")
        print(f"{'=' * 60}")
    elif level == 2:
        print(f"\n{'-' * 50}")
        print(f"{title}")
        print(f"{'-' * 50}")
    else:  # level 3
        print(f"\n{title}")
        print(f"{'~' * len(title)}")
