"""Quick start script for Social Pulse"""

import subprocess
import sys
from pathlib import Path

def check_dependencies():
    """Check if required packages are installed"""
    try:
        import streamlit
        import pandas
        import plotly
        return True
    except ImportError:
        return False

def main():
    print("🚀 Social Pulse - Quick Start")
    print("=" * 50)
    
    # Check dependencies
    if not check_dependencies():
        print("\n⚠️  Dependencies not installed!")
        print("Installing required packages...")
        subprocess.run([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
    
    print("\n✅ All dependencies ready!")
    print("\n📊 Launching dashboard...")
    print("=" * 50)
    print("\n🌐 Dashboard will open in your browser")
    print("   Press Ctrl+C to stop the server\n")
    
    # Launch Streamlit app
    subprocess.run([sys.executable, "-m", "streamlit", "run", "app.py"])

if __name__ == "__main__":
    main()
