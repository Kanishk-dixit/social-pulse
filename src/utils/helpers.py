"""Utility functions and helpers"""

import yaml
import json
from pathlib import Path
from typing import Dict, Any

def load_config(config_path: str = "config.yaml") -> Dict[str, Any]:
    """Load configuration from YAML file"""
    path = Path(config_path)
    if not path.exists():
        return {}
    
    with open(path, 'r') as f:
        return yaml.safe_load(f)

def save_results(data: Dict[str, Any], output_path: str):
    """Save results to JSON file"""
    with open(output_path, 'w') as f:
        json.dump(data, f, indent=2)

def calculate_metrics(predictions, actuals):
    """Calculate evaluation metrics"""
    from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score
    
    return {
        'accuracy': accuracy_score(actuals, predictions),
        'precision': precision_score(actuals, predictions, average='weighted'),
        'recall': recall_score(actuals, predictions, average='weighted'),
        'f1': f1_score(actuals, predictions, average='weighted')
    }
