"""
Startup script for Binance Futures Testnet Trading Bot Web Interface
This script starts the web server and provides helpful information.
"""

import os
import sys
import webbrowser
import time
from threading import Timer

def open_browser():
    """Open browser after a short delay."""
    time.sleep(2)
    webbrowser.open('http://localhost:5000')

def main():
    print("🚀 Starting Binance Futures Testnet Trading Bot Web Interface")
    print("=" * 70)
    
    # Check if .env file exists
    if not os.path.exists('.env'):
        print("❌ .env file not found!")
        print("Please create a .env file with your API keys:")
        print("BINANCE_API_KEY=your_api_key_here")
        print("BINANCE_API_SECRET=your_api_secret_here")
        return
    
    # Check if required files exist
    required_files = ['app.py', 'templates/index.html', 'static/style.css', 'static/script.js']
    missing_files = [f for f in required_files if not os.path.exists(f)]
    
    if missing_files:
        print(f"❌ Missing required files: {missing_files}")
        return
    
    print("✅ All required files found")
    print("✅ Environment configured")
    print("✅ Starting web server...")
    print("\n🌐 Web interface will be available at:")
    print("   http://localhost:5000")
    print("\n📱 Features available:")
    print("   • Real-time account balance")
    print("   • Market and limit orders")
    print("   • Order management")
    print("   • Order history")
    print("   • Mobile responsive design")
    print("\n🔒 Safety reminder:")
    print("   • This is TESTNET only - no real money")
    print("   • Uses fake trading with testnet API")
    print("   • Safe for testing and learning")
    print("\n" + "=" * 70)
    
    # Open browser automatically
    Timer(1.0, open_browser).start()
    
    # Start the Flask app
    try:
        from app import app
        print("🚀 Server starting...")
        app.run(debug=False, host='0.0.0.0', port=5000)
    except KeyboardInterrupt:
        print("\n👋 Server stopped by user")
    except Exception as e:
        print(f"\n❌ Server error: {e}")
        print("Please check your configuration and try again")

if __name__ == "__main__":
    main()
