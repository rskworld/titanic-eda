"""
Visualization Module for Titanic EDA

This module contains functions for creating visualizations of the Titanic dataset.
"""

import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
from typing import Dict, Any, Optional, List, Union
import plotly.graph_objects as go
from plotly.subplots import make_subplots

# Set style for better looking plots
plt.style.use('seaborn')
sns.set_palette("viridis")

# Constants
PLOTS_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'plots')
os.makedirs(PLOTS_DIR, exist_ok=True)

def set_plot_style() -> None:
    """Set the style for matplotlib and seaborn plots."""
    plt.rcParams['figure.figsize'] = (12, 8)
    plt.rcParams['font.size'] = 12
    plt.rcParams['axes.titlesize'] = 16
    plt.rcParams['axes.labelsize'] = 14
    plt.rcParams['xtick.labelsize'] = 12
    plt.rcParams['ytick.labelsize'] = 12
    plt.rcParams['legend.fontsize'] = 12
    sns.set_style("whitegrid")

def save_plot(fig, filename: str, dpi: int = 300, bbox_inches: str = 'tight') -> None:
    """
    Save a matplotlib or seaborn plot to file.
    
    Args:
        fig: Matplotlib figure or axis object
        filename: Name of the file to save (without extension)
        dpi: DPI for the output image
        bbox_inches: Bounding box in inches
    """
    filepath = os.path.join(PLOTS_DIR, f"{filename}.png")
    fig.savefig(filepath, dpi=dpi, bbox_inches=bbox_inches)
    plt.close(fig)
    print(f"Plot saved to {filepath}")

def plot_survival_by_feature(df: pd.DataFrame, feature: str, title: str = None, 
                           plot_type: str = 'bar', figsize: tuple = (10, 6)) -> None:
    """
    Plot survival rate by a specific feature.
    
    Args:
        df: Input DataFrame
        feature: Feature to plot survival by
        title: Plot title (if None, will be generated)
        plot_type: Type of plot ('bar', 'count', or 'point')
        figsize: Figure size
    """
    set_plot_style()
    
    if title is None:
        title = f'Survival Rate by {feature}'
    
    plt.figure(figsize=figsize)
    
    if plot_type == 'bar':
        ax = sns.barplot(x=feature, y='Survived', data=df, ci=None)
        plt.ylabel('Survival Rate')
    elif plot_type == 'count':
        ax = sns.countplot(x=feature, hue='Survived', data=df)
        plt.ylabel('Count')
    elif plot_type == 'point':
        ax = sns.pointplot(x=feature, y='Survived', data=df, ci=None)
        plt.ylabel('Survival Rate')
    
    plt.title(title)
    plt.xticks(rotation=45)
    plt.tight_layout()
    
    # Save the plot
    save_plot(plt.gcf(), f'survival_by_{feature.lower()}')
    plt.show()

def plot_age_distribution(df: pd.DataFrame, hue: str = 'Survived', 
                         bins: int = 30, figsize: tuple = (12, 6)) -> None:
    """
    Plot age distribution with survival information.
    
    Args:
        df: Input DataFrame
        hue: Variable to map plot aspects to different colors
        bins: Number of bins for the histogram
        figsize: Figure size
    """
    set_plot_style()
    plt.figure(figsize=figsize)
    
    sns.histplot(data=df, x='Age', hue=hue, bins=bins, kde=True, multiple='stack')
    plt.title('Age Distribution by Survival')
    plt.xlabel('Age')
    plt.ylabel('Count')
    plt.tight_layout()
    
    # Save the plot
    save_plot(plt.gcf(), 'age_distribution')
    plt.show()

def plot_correlation_heatmap(df: pd.DataFrame, figsize: tuple = (14, 10), 
                           annot: bool = True) -> None:
    """
    Plot a correlation heatmap for numerical features.
    
    Args:
        df: Input DataFrame
        figsize: Figure size
        annot: Whether to annotate the heatmap
    """
    set_plot_style()
    plt.figure(figsize=figsize)
    
    # Calculate correlation matrix
    corr = df.select_dtypes(include=['int64', 'float64']).corr()
    
    # Generate a mask for the upper triangle
    mask = np.triu(np.ones_like(corr, dtype=bool))
    
    # Generate a custom diverging colormap
    cmap = sns.diverging_palette(230, 20, as_cmap=True)
    
    # Draw the heatmap with the mask and correct aspect ratio
    sns.heatmap(corr, mask=mask, cmap=cmap, vmax=.3, center=0,
                square=True, linewidths=.5, cbar_kws={"shrink": .5}, 
                annot=annot, fmt=".2f")
    
    plt.title('Correlation Heatmap')
    plt.tight_layout()
    
    # Save the plot
    save_plot(plt.gcf(), 'correlation_heatmap')
    plt.show()

def plot_interactive_survival(df: pd.DataFrame, feature: str, 
                            title: str = None) -> None:
    """
    Create an interactive survival plot using Plotly.
    
    Args:
        df: Input DataFrame
        feature: Feature to visualize
        title: Plot title
    """
    if title is None:
        title = f'Survival Rate by {feature}'
    
    # Calculate survival rates
    survival_rates = df.groupby(feature)['Survived'].mean().reset_index()
    
    fig = px.bar(survival_rates, x=feature, y='Survived', 
                 title=title,
                 labels={'Survived': 'Survival Rate'},
                 color='Survived',
                 color_continuous_scale='Viridis')
    
    fig.update_layout(
        yaxis_tickformat=".0%",
        hovermode='x',
        template='plotly_white'
    )
    
    # Save the plot
    filepath = os.path.join(PLOTS_DIR, f'interactive_survival_{feature.lower()}.html')
    fig.write_html(filepath)
    print(f"Interactive plot saved to {filepath}")
    
    return fig

def generate_all_plots(df: pd.DataFrame) -> None:
    """
    Generate all standard plots for the Titanic EDA.
    
    Args:
        df: Input DataFrame
    """
    # Set plot style
    set_plot_style()
    
    # Create plots directory if it doesn't exist
    os.makedirs(PLOTS_DIR, exist_ok=True)
    
    # 1. Survival by gender
    plot_survival_by_feature(df, 'Sex', 'Survival Rate by Gender')
    
    # 2. Survival by passenger class
    plot_survival_by_feature(df, 'Pclass', 'Survival Rate by Passenger Class')
    
    # 3. Age distribution
    plot_age_distribution(df)
    
    # 4. Correlation heatmap
    plot_correlation_heatmap(df)
    
    # 5. Interactive plots
    plot_interactive_survival(df, 'Pclass')
    plot_interactive_survival(df, 'Sex')
    
    print("\nAll plots have been generated and saved to the 'plots' directory.")
