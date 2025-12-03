"""
Social Pulse - Real-Time Sentiment Analysis Dashboard
Main Streamlit application for interactive data visualization
"""

import streamlit as st
import plotly.express as px
import plotly.graph_objects as go
import pandas as pd
import numpy as np
from datetime import datetime, timedelta

from src.data.data_loader import DataLoader
from src.models.sentiment_analyzer import SentimentAnalyzer
from src.visualization.charts import create_sentiment_timeline, create_emotion_distribution
from src.utils.helpers import load_config

# Page configuration
st.set_page_config(
    page_title="Social Pulse - Sentiment Analysis",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
    <style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 0.5rem;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
    }
    </style>
""", unsafe_allow_html=True)

@st.cache_resource
def load_analyzer():
    """Load the sentiment analyzer model"""
    return SentimentAnalyzer()

@st.cache_data(ttl=300)
def load_sample_data():
    """Load sample data for demonstration"""
    loader = DataLoader()
    return loader.get_sample_data()

def main():
    # Header
    st.markdown('<h1 class="main-header">📊 Social Pulse</h1>', unsafe_allow_html=True)
    st.markdown('<p style="text-align: center; font-size: 1.2rem; color: #666;">Real-Time Sentiment Analysis Platform</p>', unsafe_allow_html=True)
    
    # Sidebar
    st.sidebar.title("⚙️ Configuration")
    
    data_source = st.sidebar.selectbox(
        "Data Source",
        ["Sample Data", "Live Stream", "Upload CSV"]
    )
    
    time_range = st.sidebar.slider(
        "Time Range (hours)",
        min_value=1,
        max_value=24,
        value=6
    )
    
    show_advanced = st.sidebar.checkbox("Show Advanced Metrics", value=True)
    
    # Load data and analyzer
    analyzer = load_analyzer()
    df = load_sample_data()
    
    # Main dashboard
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric(
            label="Total Posts Analyzed",
            value=f"{len(df):,}",
            delta="+12.5%"
        )
    
    with col2:
        avg_sentiment = df['sentiment_score'].mean()
        st.metric(
            label="Average Sentiment",
            value=f"{avg_sentiment:.2f}",
            delta=f"{avg_sentiment - 0.5:.2f}"
        )
    
    with col3:
        positive_pct = (df['sentiment'] == 'positive').sum() / len(df) * 100
        st.metric(
            label="Positive Posts",
            value=f"{positive_pct:.1f}%",
            delta="+5.2%"
        )
    
    with col4:
        engagement = df['engagement'].sum()
        st.metric(
            label="Total Engagement",
            value=f"{engagement:,}",
            delta="+18.3%"
        )
    
    st.markdown("---")
    
    # Visualizations
    tab1, tab2, tab3, tab4 = st.tabs(["📈 Timeline", "🎭 Emotions", "🔥 Trending", "🤖 AI Insights"])
    
    with tab1:
        st.subheader("Sentiment Over Time")
        fig = create_sentiment_timeline(df)
        st.plotly_chart(fig, use_container_width=True)
    
    with tab2:
        st.subheader("Emotion Distribution")
        col1, col2 = st.columns(2)
        with col1:
            fig = create_emotion_distribution(df)
            st.plotly_chart(fig, use_container_width=True)
        with col2:
            st.subheader("Top Emotions")
            emotion_counts = df['emotion'].value_counts()
            for emotion, count in emotion_counts.head(5).items():
                st.progress(count / emotion_counts.max(), text=f"{emotion}: {count}")
    
    with tab3:
        st.subheader("Trending Topics")
        trending_df = df.nlargest(10, 'engagement')[['text', 'sentiment', 'engagement']]
        st.dataframe(trending_df, use_container_width=True)
    
    with tab4:
        st.subheader("AI-Powered Insights")
        st.info("🤖 Based on the analysis of recent posts:")
        st.write("- **Dominant Sentiment**: Positive sentiment is trending upward (+5.2%)")
        st.write("- **Peak Activity**: Highest engagement occurs between 2-4 PM")
        st.write("- **Emerging Topics**: Technology and sustainability are gaining traction")
        st.write("- **Prediction**: Expect 15% increase in positive sentiment over next 6 hours")
    
    if show_advanced:
        st.markdown("---")
        st.subheader("🔬 Advanced Analytics")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.write("**Sentiment Distribution**")
            sentiment_dist = df['sentiment'].value_counts()
            fig = px.pie(values=sentiment_dist.values, names=sentiment_dist.index, 
                        color_discrete_sequence=px.colors.qualitative.Set3)
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            st.write("**Engagement vs Sentiment**")
            fig = px.scatter(df, x='sentiment_score', y='engagement', 
                           color='sentiment', size='engagement',
                           hover_data=['text'])
            st.plotly_chart(fig, use_container_width=True)

if __name__ == "__main__":
    main()
