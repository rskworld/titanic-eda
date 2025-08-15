"""
Configuration and fixtures for pytest.
"""

import os
import sys
import pytest
import pandas as pd
from pathlib import Path

# Add src directory to path
sys.path.append(str(Path(__file__).parent.parent / 'src'))

# Import the modules to test
import data_processing as dp


@pytest.fixture(scope="session")
def raw_data():
    """Fixture to load raw Titanic dataset."""
    df, _ = dp.load_data()
    return df


@pytest.fixture(scope="session")
def processed_data():
    """Fixture to load and preprocess Titanic dataset."""
    df, _ = dp.get_processed_data()
    return df


@pytest.fixture(scope="module")
def analysis_instance():
    """Fixture to create a TitanicAnalysis instance with preloaded data."""
    from analysis import TitanicAnalysis
    analysis = TitanicAnalysis()
    analysis.load_and_preprocess()
    return analysis


def pytest_configure(config):
    ""
    Configure pytest with custom markers and options.
    """
    config.addinivalue_line(
        "markers",
        "slow: mark test as slow to run"
    )
    config.addinivalue_line(
        "markers",
        "requires_internet: mark test as requiring internet connection"
    )


def pytest_addoption(parser):
    ""
    Add custom command line options to pytest.
    """
    parser.addoption(
        "--run-slow",
        action="store_true",
        default=False,
        help="run slow tests"
    )
    parser.addoption(
        "--run-integration",
        action="store_true",
        default=False,
        help="run integration tests"
    )


def pytest_collection_modifyitems(config, items):
    """
    Skip or deselect tests based on command line options.
    """
    skip_slow = pytest.mark.skip(reason="need --run-slow option to run")
    skip_integration = pytest.mark.skip(reason="need --run-integration option to run")
    
    for item in items:
        if "slow" in item.keywords and not config.getoption("--run-slow"):
            item.add_marker(skip_slow)
        if "integration" in item.keywords and not config.getoption("--run-integration"):
            item.add_marker(skip_integration)
