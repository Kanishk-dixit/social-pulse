"""Script to train the trend prediction model"""

import pandas as pd
import numpy as np
from pathlib import Path

from src.data.data_loader import DataLoader
from src.models.trend_predictor import TrendPredictor
from src.utils.helpers import save_results

def main():
    print("🚀 Starting model training...")
    
    # Load data
    print("📊 Loading data...")
    loader = DataLoader()
    df = loader.get_sample_data(n_samples=10000)
    
    # Initialize and train model
    print("🤖 Training trend prediction model...")
    predictor = TrendPredictor()
    results = predictor.train(df)
    
    print(f"\n✅ Training complete!")
    print(f"   Train Accuracy: {results['train_accuracy']:.3f}")
    print(f"   Test Accuracy: {results['test_accuracy']:.3f}")
    
    # Feature importance
    print("\n📈 Feature Importance:")
    importance = predictor.get_feature_importance()
    for feature, score in importance.items():
        print(f"   {feature}: {score:.3f}")
    
    # Make predictions on sample
    print("\n🔮 Making predictions on sample data...")
    predictions, probabilities = predictor.predict_trend(df.head(100))
    
    trending_count = predictions.sum()
    print(f"   Predicted {trending_count} posts will trend out of 100")
    
    # Save results
    output_dir = Path("models")
    output_dir.mkdir(exist_ok=True)
    
    save_results(results, "models/training_results.json")
    print(f"\n💾 Results saved to models/training_results.json")
    
    print("\n🎉 All done! Model is ready for predictions.")

if __name__ == "__main__":
    main()
