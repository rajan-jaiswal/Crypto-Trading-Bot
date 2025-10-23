"""
Test script to verify the trading bot setup.
This script checks if all modules can be imported correctly.
"""

def test_imports():
    """Test if all required modules can be imported."""
    try:
        print("Testing imports...")
        
        # Test config import
        from config import config
        print("✅ config.py imported successfully")
        
        # Test utils import
        from utils import setup_logging, validate_symbol, validate_side
        print("✅ utils.py imported successfully")
        
        # Test bot import
        from bot import BinanceFuturesBot
        print("✅ bot.py imported successfully")
        
        # Test external dependencies
        import binance
        print("✅ python-binance imported successfully")
        
        from dotenv import load_dotenv
        print("✅ python-dotenv imported successfully")
        
        from rich.console import Console
        print("✅ rich imported successfully")
        
        print("\n🎉 All imports successful! The bot is ready to use.")
        print("\nNext steps:")
        print("1. Copy env_template.txt to .env")
        print("2. Add your Binance Futures Testnet API keys to .env")
        print("3. Run: python bot.py")
        
        return True
        
    except ImportError as e:
        print(f"❌ Import error: {e}")
        print("Please install missing dependencies with: pip install -r requirements.txt")
        return False
    except Exception as e:
        print(f"❌ Unexpected error: {e}")
        return False

def test_config():
    """Test configuration setup."""
    try:
        from config import config
        print("\nTesting configuration...")
        
        # Test API key validation
        api_key, api_secret = config.get_api_credentials()
        if api_key and api_secret:
            print("✅ API keys found in environment")
        else:
            print("⚠️  API keys not found - please add them to .env file")
        
        print(f"✅ Testnet URL: {config.get_testnet_url()}")
        print(f"✅ Log level: {config.LOG_LEVEL}")
        
        return True
        
    except Exception as e:
        print(f"❌ Configuration error: {e}")
        return False

def test_utils():
    """Test utility functions."""
    try:
        from utils import validate_symbol, validate_side, validate_quantity, validate_price
        print("\nTesting utility functions...")
        
        # Test symbol validation
        assert validate_symbol("BTCUSDT") == True
        assert validate_symbol("invalid") == False
        print("✅ Symbol validation working")
        
        # Test side validation
        assert validate_side("BUY") == True
        assert validate_side("SELL") == True
        assert validate_side("INVALID") == False
        print("✅ Side validation working")
        
        # Test quantity validation
        assert validate_quantity("0.001") == True
        assert validate_quantity("0") == False
        assert validate_quantity("-1") == False
        print("✅ Quantity validation working")
        
        # Test price validation
        assert validate_price("50000.0") == True
        assert validate_price("0") == False
        assert validate_price("-100") == False
        print("✅ Price validation working")
        
        return True
        
    except Exception as e:
        print(f"❌ Utility functions error: {e}")
        return False

if __name__ == "__main__":
    print("🧪 Testing Binance Futures Testnet Trading Bot Setup")
    print("=" * 60)
    
    success = True
    success &= test_imports()
    success &= test_config()
    success &= test_utils()
    
    print("\n" + "=" * 60)
    if success:
        print("🎉 All tests passed! Your bot is ready to use.")
    else:
        print("❌ Some tests failed. Please check the errors above.")
    
    print("\nFor help, see README.md")
