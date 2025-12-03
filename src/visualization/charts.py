"""Visualization utilities for creating interactive charts"""

import plotly.express as px
import plotly.graph_objects as go
import pandas as pd
from typing import Optional

def create_sentiment_timeline(df: pd.DataFrame, 
                              time_col: str = 'timestamp',
                              sentiment_col: str = 'sentiment_score') -> go.Figure:
    """Create an interactive timeline of sentiment over time"""
    
    # Resample to hourly averages
    df_resampled = df.set_index(time_col).resample('1H')[sentiment_col].mean().reset_index()
    
    fig = go.Figure()
    
    fig.add_trace(go.Scatter(
        x=df_resampled[time_col],
        y=df_resampled[sentiment_col],
        mode='lines+markers',
        name='Sentiment Score',
        line=dict(color='#1f77b4', width=3),
        marker=dict(size=8),
        fill='tozeroy',
        fillcolor='rgba(31, 119, 180, 0.2)'
    ))
    
    # Add neutral line
    fig.add_hline(y=0.5, line_dash="dash", line_color="gray", 
                  annotation_text="Neutral", annotation_position="right")
    
    fig.update_layout(
        title="Sentiment Trend Over Time",
        xaxis_title="Time",
        yaxis_title="Sentiment Score",
        hovermode='x unified',
        template='plotly_white',
        height=400
    )
    
    return fig

def create_emotion_distribution(df: pd.DataFrame, 
                                emotion_col: str = 'emotion') -> go.Figure:
    """Create a bar chart of emotion distribution"""
    
    emotion_counts = df[emotion_col].value_counts()
    
    colors = {
        'joy': '#FFD700',
        'sadness': '#4169E1',
        'anger': '#DC143C',
        'fear': '#9370DB',
        'surprise': '#FF69B4',
        'neutral': '#808080'
    }
    
    bar_colors = [colors.get(emotion, '#808080') for emotion in emotion_counts.index]
    
    fig = go.Figure(data=[
        go.Bar(
            x=emotion_counts.index,
            y=emotion_counts.values,
            marker_color=bar_colors,
            text=emotion_counts.values,
            textposition='auto',
        )
    ])
    
    fig.update_layout(
        title="Emotion Distribution",
        xaxis_title="Emotion",
        yaxis_title="Count",
        template='plotly_white',
        height=400
    )
    
    return fig

def create_engagement_heatmap(df: pd.DataFrame) -> go.Figure:
    """Create a heatmap of engagement by hour and day"""
    
    df['hour'] = pd.to_datetime(df['timestamp']).dt.hour
    df['day'] = pd.to_datetime(df['timestamp']).dt.day_name()
    
    pivot = df.pivot_table(values='engagement', index='day', 
                          columns='hour', aggfunc='mean')
    
    fig = go.Figure(data=go.Heatmap(
        z=pivot.values,
        x=pivot.columns,
        y=pivot.index,
        colorscale='Viridis'
    ))
    
    fig.update_layout(
        title="Engagement Heatmap by Day and Hour",
        xaxis_title="Hour of Day",
        yaxis_title="Day of Week",
        template='plotly_white'
    )
    
    return fig
