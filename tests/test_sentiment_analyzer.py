"""Tests for sentiment analyzer"""

import pytest
import sys
sys.path.append('..')

from src.models.sentiment_analyzer import SentimentAnalyzer

def test_analyzer_initialization():
    """Test that analyzer initializes correctly"""
    analyzer = SentimentAnalyzer()
    assert analyzer is not None
    assert analyzer.model_name == "distilbert-base-uncased"

def test_sentiment_analysis():
    """Test sentiment analysis returns valid scores"""
    analyzer = SentimentAnalyzer()
    result = analyzer.analyze_sentiment("This is a great product!")
    
    assert isinstance(result, dict)
    assert 'positive' in result
    assert 'negative' in result
    assert 'neutral' in result
    assert all(0 <= score <= 1 for score in result.values())

def test_batch_analysis():
    """Test batch sentiment analysis"""
    analyzer = SentimentAnalyzer()
    texts = ["Great!", "Terrible!", "Okay"]
    results = analyzer.batch_analyze(texts)
    
    assert len(results) == 3
    assert all(isinstance(r, dict) for r in results)

def test_emotion_detection():
    """Test emotion detection"""
    analyzer = SentimentAnalyzer()
    emotion, confidence = analyzer.detect_emotion("I'm so happy!")
    
    assert isinstance(emotion, str)
    assert isinstance(confidence, float)
    assert 0 <= confidence <= 1
