"""
Demo script showcasing Social Pulse capabilities
Run this to see the project in action without the dashboard
"""

import pandas as pd
import numpy as np
from datetime import datetime
import sys

from src.data.data_loader import DataLoader
from src.models.sentiment_analyzer import SentimentAnalyzer
from src.models.trend_predictor import TrendPredictor
from src.utils.helpers import calculate_metrics

def print_header(text):
    """Print formatted header"""
    print("\n" + "=" * 60)
    print(f"  {text}")
    print("=" * 60)

def main():
    # Display logo
    try:
        with open('LOGO.txt', 'r', encoding='utf-8') as f:
            print(f.read())
    except:
        print("\n🎯 Social Pulse - Interactive Demo")
    
    print("\nShowcasing real-time sentiment analysis capabilities\n")
    
    # 1. Load Data
    print_header("📊 Step 1: Loading Sample Data")
    loader = DataLoader()
    df = loader.get_sample_data(n_samples=2000)
    print(f"✅ Loaded {len(df):,} social media posts")
    print(f"   Time range: {df['timestamp'].min()} to {df['timestamp'].max()}")
    print(f"   Platforms: {', '.join(df['platform'].unique())}")
    
    # 2. Sentiment Analysis
    print_header("🎭 Step 2: Sentiment Analysis")
    analyzer = SentimentAnalyzer()
    
    sample_texts = [
        "This is absolutely amazing! Best product ever!",
        "Terrible experience, very disappointed.",
        "It's okay, nothing special really."
    ]
    
    print("\nAnalyzing sample texts:")
    for i, text in enumerate(sample_texts, 1):
        result = analyzer.analyze_sentiment(text)
        label = analyzer.get_sentiment_label(result)
        print(f"\n{i}. \"{text}\"")
        print(f"   → Sentiment: {label.upper()}")
        print(f"   → Scores: {', '.join(f'{k}: {v:.2f}' for k, v in result.items())}")
    
    # 3. Data Statistics
    print_header("📈 Step 3: Dataset Statistics")
    
    sentiment_dist = df['sentiment'].value_counts()
    print("\nSentiment Distribution:")
    for sentiment, count in sentiment_dist.items():
        pct = (count / len(df)) * 100
        bar = "█" * int(pct / 2)
        print(f"   {sentiment:8s}: {bar} {pct:.1f}% ({count:,} posts)")
    
    print(f"\nEngagement Metrics:")
    print(f"   Total Engagement: {df['engagement'].sum():,}")
    print(f"   Average per Post: {df['engagement'].mean():.0f}")
    print(f"   Median: {df['engagement'].median():.0f}")
    print(f"   Top Post: {df['engagement'].max():,} engagements")
    
    # 4. Emotion Analysis
    print_header("🎨 Step 4: Emotion Detection")
    
    emotion_dist = df['emotion'].value_counts()
    print("\nTop Emotions Detected:")
    for i, (emotion, count) in enumerate(emotion_dist.head(5).items(), 1):
        pct = (count / len(df)) * 100
        emoji = {'joy': '😊', 'sadness': '😢', 'anger': '😠', 
                'fear': '😨', 'surprise': '😲'}.get(emotion, '😐')
        print(f"   {i}. {emoji} {emotion.capitalize():10s}: {count:,} ({pct:.1f}%)")
    
    # 5. Platform Comparison
    print_header("📱 Step 5: Platform Analysis")
    
    platform_stats = df.groupby('platform').agg({
        'sentiment_score': 'mean',
        'engagement': ['sum', 'mean'],
        'text': 'count'
    }).round(2)
    
    print("\nPlatform Performance:")
    for platform in df['platform'].unique():
        data = df[df['platform'] == platform]
        avg_sentiment = data['sentiment_score'].mean()
        total_posts = len(data)
        total_engagement = data['engagement'].sum()
        
        print(f"\n   {platform}:")
        print(f"      Posts: {total_posts:,}")
        print(f"      Avg Sentiment: {avg_sentiment:.3f}")
        print(f"      Total Engagement: {total_engagement:,}")
    
    # 6. Trend Prediction
    print_header("🔮 Step 6: Trend Prediction")
    
    predictor = TrendPredictor()
    print("\n⏳ Training trend prediction model...")
    results = predictor.train(df)
    
    print(f"✅ Model trained successfully!")
    print(f"   Training Accuracy: {results['train_accuracy']:.1%}")
    print(f"   Testing Accuracy: {results['test_accuracy']:.1%}")
    
    # Make predictions
    sample_df = df.head(50)
    predictions, probabilities = predictor.predict_trend(sample_df)
    
    trending_count = predictions.sum()
    print(f"\n📊 Predictions on 50 recent posts:")
    print(f"   {trending_count} posts predicted to trend")
    print(f"   {50 - trending_count} posts unlikely to trend")
    
    # Feature importance
    print("\n🎯 Most Important Features for Trending:")
    importance = predictor.get_feature_importance()
    for i, (feature, score) in enumerate(importance.items(), 1):
        bar = "▓" * int(score * 30)
        print(f"   {i}. {feature:15s}: {bar} {score:.3f}")
    
    # 7. Key Insights
    print_header("💡 Step 7: Key Insights")
    
    positive_pct = (df['sentiment'] == 'positive').sum() / len(df) * 100
    top_emotion = df['emotion'].value_counts().index[0]
    best_platform = df.groupby('platform')['engagement'].sum().idxmax()
    
    print("\n🎯 Summary:")
    print(f"   • {positive_pct:.1f}% of posts have positive sentiment")
    print(f"   • '{top_emotion}' is the dominant emotion")
    print(f"   • {best_platform} has the highest total engagement")
    print(f"   • Average sentiment score: {df['sentiment_score'].mean():.3f}/1.0")
    
    print("\n📈 Recommendations:")
    print("   • Focus content strategy on positive, joy-inducing posts")
    print("   • Peak engagement times should be targeted for posting")
    print("   • Monitor trending topics for early viral detection")
    
    print_header("✨ Demo Complete!")
    print("\n🚀 Next Steps:")
    print("   1. Run 'streamlit run app.py' for interactive dashboard")
    print("   2. Explore 'notebooks/01_exploratory_analysis.ipynb'")
    print("   3. Train custom models with 'python train_model.py'")
    print("\n💪 Ready to knock some socks off!\n")

if __name__ == "__main__":
    main()
