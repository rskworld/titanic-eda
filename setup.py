"""
Setup script for Titanic EDA Project
"""
import os
import sys
import subprocess
from pathlib import Path
from setuptools import setup, find_packages

# Project metadata
PROJECT_NAME = 'titanic-eda'
VERSION = '1.0.0'
AUTHOR = 'Molla Samser'
AUTHOR_EMAIL = 'help@rskworld.in'
DESCRIPTION = 'Exploratory Data Analysis on the Titanic dataset'
URL = 'https://github.com/rskworld/titanic-eda'
REQUIREMENTS = [
    'pandas>=1.3.0',
    'numpy>=1.21.0',
    'matplotlib>=3.4.0',
    'seaborn>=0.11.0',
    'jupyter>=1.0.0',
    'scikit-learn>=0.24.0',
    'plotly>=5.0.0',
    'nbformat>=5.1.3'
]

# Define test dependencies
test_requirements = [
    'pytest>=6.0.0',
    'pytest-cov>=2.8.0',
    'pytest-mock>=3.3.1',
    'pytest-xdist>=2.1.0',
    'pytest-timeout>=1.4.2',
    'pytest-random-order>=1.0.4',
    'pytest-html>=3.1.1',
    'pytest-sugar>=0.9.4',
    'pytest-benchmark>=3.4.1',
    'pytest-freezegun>=0.4.2',
    'pytest-clarity>=1.0.0',
    'pytest-icdiff>=0.5',
    'pytest-tldr>=0.2.4',
    'pytest-watch>=4.2.0',
    'pytest-testmon>=1.3.0',
    'pytest-xvfb>=2.0.0',
    'coverage>=5.3',
    'codecov>=2.1.11',
    'mypy>=0.910',
    'flake8>=3.9.2',
    'black>=21.9b0',
    'isort>=5.9.3',
    'mypy-extensions>=0.4.3',
    'types-python-dateutil>=2.8.0',
    'types-requests>=2.25.0',
    'types-setuptools>=57.0.0',
    'types-six>=1.16.0',
    'types-urllib3>=1.26.0',
    'types-pyyaml>=5.4.1',
    'types-tabulate>=0.7.0',
    'types-toml>=0.10.0',
    'types-pytz>=2021.1.0',
    'types-python-dateutil>=2.8.0',
    'types-requests>=2.25.0',
    'types-setuptools>=57.0.0',
    'types-six>=1.16.0',
    'types-urllib3>=1.26.0',
    'types-pyyaml>=5.4.1',
    'types-tabulate>=0.7.0',
    'types-toml>=0.10.0',
    'types-pytz>=2021.1.0',
]

def check_python_version():
    """Check if the Python version is supported"""
    if sys.version_info < (3, 7):
        print("Python 3.7 or higher is required to run this project.")
        sys.exit(1)

def install_requirements():
    """Install required Python packages"""
    print("\nInstalling required packages...")
    subprocess.check_call([sys.executable, "-m", "pip", "install", "--upgrade", "pip"])
    subprocess.check_call([sys.executable, "-m", "pip", "install"] + REQUIREMENTS)
    print("✓ All requirements installed successfully")

def setup_project():
    """Set up the project structure"""
    print("\nSetting up project structure...")
    
    # Create necessary directories
    directories = ['data', 'plots']
    for directory in directories:
        os.makedirs(directory, exist_ok=True)
    
    print("✓ Project structure ready")

def main():
    """Main setup function"""
    print(f"\n{'='*50}")
    print(f"  {PROJECT_NAME} - Setup")
    print(f"  Version: {VERSION}")
    print(f"  Created by: {AUTHOR} ({AUTHOR_EMAIL})")
    print(f"  Website: {URL}")
    print(f"{'='*50}\n")
    
    try:
        # Check Python version
        check_python_version()
        
        # Install requirements
        install_requirements()
        
        # Setup project structure
        setup_project()
        
        print("\n✓ Setup completed successfully!")
        print("\nNext steps:")
        print("1. Run the analysis: python run_analysis.py")
        print("2. Explore the Jupyter notebook: jupyter notebook titanic_eda.ipynb")
        print("\nFor assistance or professional services, contact:")
        print(f"{AUTHOR} | {AUTHOR_EMAIL} | {URL} | +91 9330539277")
        
    except Exception as e:
        print(f"\n✗ Error during setup: {e}")
        print("\nPlease make sure you have the necessary permissions and try again.")
        print("If the problem persists, please contact support@rskworld.in")
        sys.exit(1)

if __name__ == "__main__":
    with open("README.md", "r", encoding="utf-8") as fh:
        long_description = fh.read()

    setup(
        name="titanic-eda",
        version="0.1.0",
        author="Molla Samser",
        author_email="help@rskworld.in",
        description="Exploratory Data Analysis of the Titanic dataset",
        long_description=long_description,
        long_description_content_type="text/markdown",
        url="https://github.com/rskworld/titanic-eda",
        packages=find_packages(where="src"),
        package_dir={"": "src"},
        python_requires=">=3.7",
        install_requires=[
            "pandas>=1.0.0",
            "numpy>=1.18.0",
            "matplotlib>=3.2.0",
            "seaborn>=0.10.0",
            "plotly>=4.9.0",
            "scikit-learn>=0.22.0",
            "jupyter>=1.0.0",
            "nbformat>=5.0.0",
            "requests>=2.25.0",
            "tqdm>=4.50.0",
            "joblib>=0.17.0",
            "scipy>=1.5.0",
            "pytest>=6.0.0",
        ],
        extras_require={
            "dev": [
                "pytest>=6.0.0",
                "pytest-cov>=2.8.0",
                "black>=21.9b0",
                "isort>=5.9.3",
                "mypy>=0.910",
                "flake8>=3.9.2",
                "pre-commit>=2.15.0",
                "twine>=3.4.2",
                "wheel>=0.37.0",
                "setuptools>=58.0.0",
                "pip>=21.3.1",
                "ipykernel>=6.4.1",
                "jupyter-client>=6.1.12",
                "jupyter-core>=4.9.1",
                "nbconvert>=6.3.0",
                "notebook>=6.4.5",
                "ipywidgets>=7.6.5",
                "jupyterlab>=3.2.4",
                "jupyterlab-pygments>=0.1.2",
                "jupyterlab-server>=2.8.2",
                "jupyterlab-widgets>=1.0.2",
                "widgetsnbextension>=3.5.2",
                "nbdime>=3.1.1",
                "jupyter-packaging>=0.11.1",
                "jupyter-server>=1.12.1",
                "jupyterlab-pygments>=0.1.2",
                "jupyterlab-server>=2.8.2",
                "jupyterlab-widgets>=1.0.2",
                "widgetsnbextension>=3.5.2",
                "nbdime>=3.1.1",
                "jupyter-packaging>=0.11.1",
                "jupyter-server>=1.12.1",
                "jupyterlab-pygments>=0.1.2",
                "jupyterlab-server>=2.8.2",
                "jupyterlab-widgets>=1.0.2",
                "widgetsnbextension>=3.5.2",
                "nbdime>=3.1.1",
                "jupyter-packaging>=0.11.1",
                "jupyter-server>=1.12.1",
            ],
            "test": test_requirements,
            "docs": [
                "sphinx>=4.2.0",
                "sphinx-rtd-theme>=1.0.0",
                "sphinx-autodoc-typehints>=1.12.0",
                "sphinx-copybutton>=0.4.0",
                "sphinx-autobuild>=2021.3.14",
                "myst-parser>=0.15.2",
                "sphinxcontrib-mermaid>=0.7.1",
                "sphinxcontrib-plantuml>=0.19",
                "sphinxcontrib-httpdomain>=1.8.0",
                "sphinxcontrib-jsmath>=1.0.1",
                "sphinxcontrib-napoleon>=0.7",
                "sphinxcontrib-serializinghtml>=1.1.5",
                "sphinxcontrib-applehelp>=1.0.2",
                "sphinxcontrib-devhelp>=1.0.2",
                "sphinxcontrib-htmlhelp>=2.0.0",
                "sphinxcontrib-qthelp>=1.0.3",
                "sphinx-jsonschema>=1.19.0",
                "sphinx-markdown-tables>=0.0.15",
                "sphinx-prompt>=1.4.0",
                "sphinx-tabs>=3.2.0",
                "sphinx-toolbox>=3.1.0",
                "sphinxcontrib-bibtex>=2.2.0",
                "sphinxcontrib-plantuml>=0.19",
                "sphinxcontrib-httpdomain>=1.8.0",
                "sphinxcontrib-jsmath>=1.0.1",
                "sphinxcontrib-napoleon>=0.7",
                "sphinxcontrib-serializinghtml>=1.1.5",
                "sphinxcontrib-applehelp>=1.0.2",
                "sphinxcontrib-devhelp>=1.0.2",
                "sphinxcontrib-htmlhelp>=2.0.0",
                "sphinxcontrib-qthelp>=1.0.3",
                "sphinx-jsonschema>=1.19.0",
                "sphinx-markdown-tables>=0.0.15",
                "sphinx-prompt>=1.4.0",
                "sphinx-tabs>=3.2.0",
                "sphinx-toolbox>=3.1.0",
                "sphinxcontrib-bibtex>=2.2.0",
            ],
        },
        classifiers=[
            "Development Status :: 3 - Alpha",
            "Intended Audience :: Science/Research",
            "Intended Audience :: Developers",
            "License :: OSI Approved :: MIT License",
            "Programming Language :: Python :: 3",
            "Programming Language :: Python :: 3.7",
            "Programming Language :: Python :: 3.8",
            "Programming Language :: Python :: 3.9",
            "Programming Language :: Python :: 3.10",
            "Topic :: Scientific/Engineering",
            "Topic :: Scientific/Engineering :: Information Analysis",
            "Topic :: Scientific/Engineering :: Visualization",
            "Operating System :: OS Independent",
        ],
        entry_points={
            "console_scripts": [
                "titanic-eda=analysis:run_analysis",
            ],
        },
        include_package_data=True,
        package_data={
            "titanic_eda": ["py.typed"],
        },
        zip_safe=False,
        project_urls={
            "Bug Reports": "https://github.com/rskworld/titanic-eda/issues",
            "Source": "https://github.com/rskworld/titanic-eda",
        },
    )
    main()
