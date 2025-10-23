"""
Configuration module for Binance Futures Testnet Trading Bot.
Handles environment variables and API configuration.
"""

import os
from dotenv import load_dotenv
from typing import Optional

class Config:
    """Configuration class for the trading bot."""
    
    def __init__(self):
        """Initialize configuration by loading environment variables."""
        load_dotenv()
        
        # Binance Futures Testnet API configuration
        self.API_KEY = os.getenv("BINANCE_API_KEY")
        self.API_SECRET = os.getenv("BINANCE_API_SECRET")
        self.TESTNET_URL = "https://testnet.binancefuture.com"
        
        # Trading configuration
        self.DEFAULT_SYMBOL = "BTCUSDT"
        self.MIN_QUANTITY = 0.001
        self.MAX_QUANTITY = 1000.0
        
        # Logging configuration
        self.LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
        self.LOG_FILE = "logs/trading_bot.log"
        
    def validate_api_keys(self) -> bool:
        """
        Validate that API keys are present and not empty.
        
        Returns:
            bool: True if API keys are valid, False otherwise
        """
        if not self.API_KEY or not self.API_SECRET:
            return False
        
        if len(self.API_KEY.strip()) == 0 or len(self.API_SECRET.strip()) == 0:
            return False
            
        return True
    
    def get_api_credentials(self) -> tuple[Optional[str], Optional[str]]:
        """
        Get API credentials as a tuple.
        
        Returns:
            tuple: (api_key, api_secret) or (None, None) if invalid
        """
        if self.validate_api_keys():
            return self.API_KEY, self.API_SECRET
        return None, None
    
    def get_testnet_url(self) -> str:
        """Get the Binance Futures Testnet URL."""
        return self.TESTNET_URL

# Global config instance
config = Config()
