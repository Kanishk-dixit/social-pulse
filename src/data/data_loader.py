"""Data loading and preprocessing utilities"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
from typing import Optional, Dict, List

class DataLoader:
    """Handle data loading from various sources"""
    
    def __init__(self, config: Optional[Dict] = None):
        self.config = config or {}
    
    def get_sample_data(self, n_samples: int = 1000) -> pd.DataFrame:
        """Generate sample social media data for demonstration"""
        np.random.seed(42)
        
        # Generate timestamps
        end_time = datetime.now()
        start_time = end_time - timedelta(hours=24)
        timestamps = pd.date_range(start=start_time, end=end_time, periods=n_samples)
        
        # Sample texts
        sample_texts = [
            "This is amazing! Love the new features",
            "Not happy with the recent changes",
            "Just okay, nothing special",
            "Absolutely fantastic experience!",
            "Disappointed with the service",
            "Pretty good overall",
            "This is terrible, very upset",
            "Wonderful product, highly recommend",
            "Could be better, needs improvement",
            "Exceeded my expectations!"
        ]
        
        # Generate data
        data = {
            'timestamp': timestamps,
            'text': np.random.choice(sample_texts, n_samples),
            'sentiment': np.random.choice(['positive', 'negative', 'neutral'], 
                                         n_samples, p=[0.5, 0.2, 0.3]),
            'sentiment_score': np.random.beta(5, 2, n_samples),
            'emotion': np.random.choice(['joy', 'sadness', 'anger', 'fear', 'surprise'], 
                                       n_samples, p=[0.4, 0.2, 0.15, 0.1, 0.15]),
            'engagement': np.random.exponential(100, n_samples).astype(int),
            'platform': np.random.choice(['Twitter', 'Reddit', 'Facebook'], n_samples)
        }
        
        df = pd.DataFrame(data)
        df = df.sort_values('timestamp').reset_index(drop=True)
        
        return df
    
    def load_from_csv(self, filepath: str) -> pd.DataFrame:
        """Load data from CSV file"""
        return pd.read_csv(filepath, parse_dates=['timestamp'])
    
    def preprocess(self, df: pd.DataFrame) -> pd.DataFrame:
        """Clean and preprocess the data"""
        df = df.copy()
        
        # Remove duplicates
        df = df.drop_duplicates(subset=['text'])
        
        # Handle missing values
        df = df.dropna(subset=['text'])
        
        # Clean text
        df['text_clean'] = df['text'].str.lower().str.strip()
        
        return df
