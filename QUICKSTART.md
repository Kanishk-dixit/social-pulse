# Quick Start Guide

Get Social Pulse up and running in 3 minutes!

## Installation

```bash
# Clone or download the project
cd social-pulse

# Install dependencies
pip install -r requirements.txt
```

## Run the Dashboard

### Option 1: Quick Launch
```bash
python run.py
```

### Option 2: Direct Streamlit
```bash
streamlit run app.py
```

The dashboard will open automatically in your browser at `http://localhost:8501`

## Explore the Notebooks

```bash
# Start Jupyter
jupyter notebook

# Open notebooks/01_exploratory_analysis.ipynb
```

## Train the Model

```bash
python train_model.py
```

## Run Tests

```bash
pytest tests/
```

## What to Try

1. **Dashboard**: Explore real-time sentiment trends and emotion analysis
2. **Notebook**: Run the exploratory analysis to see data insights
3. **Model Training**: Train the trend prediction model
4. **Customize**: Modify `config.yaml` to adjust settings

## Next Steps

- Add your own data sources (Twitter API, Reddit, etc.)
- Fine-tune the sentiment models
- Deploy to cloud (Streamlit Cloud, Heroku, AWS)
- Add more visualizations and metrics

## Troubleshooting

**Issue**: Dependencies fail to install
- **Solution**: Use a virtual environment: `python -m venv venv`

**Issue**: Dashboard won't start
- **Solution**: Check if port 8501 is available

**Issue**: Model training is slow
- **Solution**: Reduce `sample_size` in config.yaml

## Need Help?

Check the main README.md for detailed documentation.
