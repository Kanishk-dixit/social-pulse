"""Tests for data loader"""

import pytest
import pandas as pd
import sys
sys.path.append('..')

from src.data.data_loader import DataLoader

def test_sample_data_generation():
    """Test sample data generation"""
    loader = DataLoader()
    df = loader.get_sample_data(n_samples=100)
    
    assert isinstance(df, pd.DataFrame)
    assert len(df) == 100
    assert 'timestamp' in df.columns
    assert 'text' in df.columns
    assert 'sentiment' in df.columns

def test_data_preprocessing():
    """Test data preprocessing"""
    loader = DataLoader()
    df = loader.get_sample_data(n_samples=50)
    df_clean = loader.preprocess(df)
    
    assert isinstance(df_clean, pd.DataFrame)
    assert 'text_clean' in df_clean.columns
    assert len(df_clean) <= len(df)  # May remove duplicates
