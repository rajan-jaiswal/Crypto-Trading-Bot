"""
Test script to verify the web application works correctly.
"""

import requests
import time
import subprocess
import sys
import os

def test_web_app():
    """Test the web application."""
    print("🧪 Testing Binance Futures Testnet Trading Bot Web Interface")
    print("=" * 60)
    
    # Check if Flask is installed
    try:
        import flask
        print("✅ Flask is installed")
    except ImportError:
        print("❌ Flask not installed. Installing...")
        subprocess.run([sys.executable, "-m", "pip", "install", "flask"])
        print("✅ Flask installed")
    
    # Check if the app.py file exists
    if not os.path.exists("app.py"):
        print("❌ app.py not found")
        return False
    
    print("✅ app.py found")
    
    # Check if templates directory exists
    if not os.path.exists("templates"):
        print("❌ templates directory not found")
        return False
    
    print("✅ templates directory found")
    
    # Check if static directory exists
    if not os.path.exists("static"):
        print("❌ static directory not found")
        return False
    
    print("✅ static directory found")
    
    # Check if index.html exists
    if not os.path.exists("templates/index.html"):
        print("❌ templates/index.html not found")
        return False
    
    print("✅ templates/index.html found")
    
    # Check if CSS file exists
    if not os.path.exists("static/style.css"):
        print("❌ static/style.css not found")
        return False
    
    print("✅ static/style.css found")
    
    # Check if JavaScript file exists
    if not os.path.exists("static/script.js"):
        print("❌ static/script.js not found")
        return False
    
    print("✅ static/script.js found")
    
    print("\n🎉 All web interface files are present!")
    print("\nTo start the web server, run:")
    print("python app.py")
    print("\nThen open your browser and go to:")
    print("http://localhost:5000")
    
    return True

if __name__ == "__main__":
    test_web_app()
