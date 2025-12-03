"""Machine learning model for predicting trending topics"""

import numpy as np
import pandas as pd
from typing import List, Tuple, Optional
from sklearn.ensemble import RandomForestClassifier, GradientBoostingRegressor
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split

class TrendPredictor:
    """Predict which topics will trend based on historical data"""
    
    def __init__(self):
        self.classifier = RandomForestClassifier(n_estimators=100, random_state=42)
        self.regressor = GradientBoostingRegressor(n_estimators=100, random_state=42)
        self.scaler = StandardScaler()
        self.is_trained = False
    
    def prepare_features(self, df: pd.DataFrame) -> np.ndarray:
        """Extract features for prediction"""
        features = []
        
        # Time-based features
        df['hour'] = pd.to_datetime(df['timestamp']).dt.hour
        df['day_of_week'] = pd.to_datetime(df['timestamp']).dt.dayofweek
        
        # Sentiment features
        features.append(df['sentiment_score'].values.reshape(-1, 1))
        
        # Engagement features
        features.append(df['engagement'].values.reshape(-1, 1))
        
        # Time features
        features.append(df['hour'].values.reshape(-1, 1))
        features.append(df['day_of_week'].values.reshape(-1, 1))
        
        X = np.hstack(features)
        return X
    
    def train(self, df: pd.DataFrame, target_col: str = 'will_trend'):
        """Train the prediction model"""
        X = self.prepare_features(df)
        
        # Create synthetic target if not exists
        if target_col not in df.columns:
            # Define trending as high engagement + positive sentiment
            threshold = df['engagement'].quantile(0.75)
            df[target_col] = ((df['engagement'] > threshold) & 
                             (df['sentiment_score'] > 0.6)).astype(int)
        
        y = df[target_col].values
        
        # Split data
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=0.2, random_state=42
        )
        
        # Scale features
        X_train_scaled = self.scaler.fit_transform(X_train)
        X_test_scaled = self.scaler.transform(X_test)
        
        # Train classifier
        self.classifier.fit(X_train_scaled, y_train)
        
        # Calculate accuracy
        train_score = self.classifier.score(X_train_scaled, y_train)
        test_score = self.classifier.score(X_test_scaled, y_test)
        
        self.is_trained = True
        
        return {
            'train_accuracy': train_score,
            'test_accuracy': test_score,
            'feature_importance': self.classifier.feature_importances_
        }
    
    def predict_trend(self, df: pd.DataFrame) -> np.ndarray:
        """Predict if posts will trend"""
        if not self.is_trained:
            raise ValueError("Model must be trained before prediction")
        
        X = self.prepare_features(df)
        X_scaled = self.scaler.transform(X)
        
        predictions = self.classifier.predict(X_scaled)
        probabilities = self.classifier.predict_proba(X_scaled)
        
        return predictions, probabilities
    
    def predict_engagement(self, df: pd.DataFrame) -> np.ndarray:
        """Predict future engagement levels"""
        X = self.prepare_features(df)
        X_scaled = self.scaler.transform(X)
        
        return self.regressor.predict(X_scaled)
    
    def get_feature_importance(self) -> dict:
        """Get feature importance scores"""
        if not self.is_trained:
            return {}
        
        feature_names = ['sentiment_score', 'engagement', 'hour', 'day_of_week']
        importance = dict(zip(feature_names, self.classifier.feature_importances_))
        
        return dict(sorted(importance.items(), key=lambda x: x[1], reverse=True))
