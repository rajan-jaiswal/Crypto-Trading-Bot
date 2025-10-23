"""
Binance Futures Testnet Trading Bot
Main trading bot class with CLI interface for placing orders.
"""

import sys
from binance import Client
from binance.exceptions import BinanceAPIException, BinanceOrderException
from config import config
from utils import (
    setup_logging, validate_symbol, validate_side, validate_quantity, validate_price,
    format_order_response, display_order_table, display_success_message, 
    display_error_message, display_warning_message, display_info_message,
    get_user_input, format_balance
)
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.prompt import Prompt, Confirm
from rich import print as rprint

console = Console()

class BinanceFuturesBot:
    """Main trading bot class for Binance Futures Testnet."""
    
    def __init__(self):
        """Initialize the trading bot."""
        self.logger = setup_logging(config.LOG_LEVEL, config.LOG_FILE)
        self.client = None
        self.connected = False
        
        # Initialize connection
        self._connect()
    
    def _connect(self) -> bool:
        """
        Connect to Binance Futures Testnet.
        
        Returns:
            bool: True if connection successful, False otherwise
        """
        try:
            api_key, api_secret = config.get_api_credentials()
            
            if not api_key or not api_secret:
                display_error_message("API keys not found in environment variables!")
                self.logger.error("API keys not found in environment variables")
                return False
            
            # Initialize Binance client with testnet URL
            self.client = Client(api_key, api_secret)
            self.client.FUTURES_URL = config.get_testnet_url()
            
            # Test connection
            account_info = self.client.futures_account()
            self.connected = True
            
            display_success_message("Successfully connected to Binance Futures Testnet!")
            self.logger.info("Successfully connected to Binance Futures Testnet")
            
            return True
            
        except BinanceAPIException as e:
            display_error_message(f"Binance API Error: {e.message}")
            self.logger.error(f"Binance API Error: {e.message}")
            return False
        except Exception as e:
            display_error_message(f"Connection Error: {str(e)}")
            self.logger.error(f"Connection Error: {str(e)}")
            return False
    
    def place_market_order(self, symbol: str, side: str, quantity: float) -> dict:
        """
        Place a market order.
        
        Args:
            symbol: Trading symbol (e.g., 'BTCUSDT')
            side: Order side ('BUY' or 'SELL')
            quantity: Order quantity
            
        Returns:
            dict: Order response from Binance API
        """
        try:
            if not self.connected:
                raise Exception("Not connected to Binance API")
            
            # Validate inputs
            if not validate_symbol(symbol):
                raise ValueError(f"Invalid symbol: {symbol}")
            if not validate_side(side):
                raise ValueError(f"Invalid side: {side}")
            if not validate_quantity(quantity):
                raise ValueError(f"Invalid quantity: {quantity}")
            
            # Place market order
            order = self.client.futures_create_order(
                symbol=symbol.upper(),
                side=side.upper(),
                type='MARKET',
                quantity=quantity
            )
            
            self.logger.info(f"Market order placed: {symbol} {side} {quantity}")
            return order
            
        except BinanceAPIException as e:
            self.logger.error(f"Binance API Error in market order: {e.message}")
            raise e
        except Exception as e:
            self.logger.error(f"Error placing market order: {str(e)}")
            raise e
    
    def place_limit_order(self, symbol: str, side: str, quantity: float, price: float) -> dict:
        """
        Place a limit order.
        
        Args:
            symbol: Trading symbol (e.g., 'BTCUSDT')
            side: Order side ('BUY' or 'SELL')
            quantity: Order quantity
            price: Order price
            
        Returns:
            dict: Order response from Binance API
        """
        try:
            if not self.connected:
                raise Exception("Not connected to Binance API")
            
            # Validate inputs
            if not validate_symbol(symbol):
                raise ValueError(f"Invalid symbol: {symbol}")
            if not validate_side(side):
                raise ValueError(f"Invalid side: {side}")
            if not validate_quantity(quantity):
                raise ValueError(f"Invalid quantity: {quantity}")
            if not validate_price(price):
                raise ValueError(f"Invalid price: {price}")
            
            # Place limit order
            order = self.client.futures_create_order(
                symbol=symbol.upper(),
                side=side.upper(),
                type='LIMIT',
                quantity=quantity,
                price=price,
                timeInForce='GTC'  # Good Till Cancel
            )
            
            self.logger.info(f"Limit order placed: {symbol} {side} {quantity} @ {price}")
            return order
            
        except BinanceAPIException as e:
            self.logger.error(f"Binance API Error in limit order: {e.message}")
            raise e
        except Exception as e:
            self.logger.error(f"Error placing limit order: {str(e)}")
            raise e
    
    def place_stop_limit_order(self, symbol: str, side: str, quantity: float, 
                              price: float, stop_price: float) -> dict:
        """
        Place a stop-limit order.
        
        Args:
            symbol: Trading symbol (e.g., 'BTCUSDT')
            side: Order side ('BUY' or 'SELL')
            quantity: Order quantity
            price: Order price
            stop_price: Stop price
            
        Returns:
            dict: Order response from Binance API
        """
        try:
            if not self.connected:
                raise Exception("Not connected to Binance API")
            
            # Validate inputs
            if not validate_symbol(symbol):
                raise ValueError(f"Invalid symbol: {symbol}")
            if not validate_side(side):
                raise ValueError(f"Invalid side: {side}")
            if not validate_quantity(quantity):
                raise ValueError(f"Invalid quantity: {quantity}")
            if not validate_price(price):
                raise ValueError(f"Invalid price: {price}")
            if not validate_price(stop_price):
                raise ValueError(f"Invalid stop price: {stop_price}")
            
            # Place stop-limit order
            order = self.client.futures_create_order(
                symbol=symbol.upper(),
                side=side.upper(),
                type='STOP_MARKET',
                quantity=quantity,
                stopPrice=stop_price,
                timeInForce='GTC'
            )
            
            self.logger.info(f"Stop-limit order placed: {symbol} {side} {quantity} @ {price} stop: {stop_price}")
            return order
            
        except BinanceAPIException as e:
            self.logger.error(f"Binance API Error in stop-limit order: {e.message}")
            raise e
        except Exception as e:
            self.logger.error(f"Error placing stop-limit order: {str(e)}")
            raise e
    
    def get_account_info(self) -> dict:
        """
        Get account information.
        
        Returns:
            dict: Account information from Binance API
        """
        try:
            if not self.connected:
                raise Exception("Not connected to Binance API")
            
            account_info = self.client.futures_account()
            self.logger.info("Account info retrieved successfully")
            return account_info
            
        except BinanceAPIException as e:
            self.logger.error(f"Binance API Error getting account info: {e.message}")
            raise e
        except Exception as e:
            self.logger.error(f"Error getting account info: {str(e)}")
            raise e
    
    def get_open_orders(self, symbol: str = None) -> list:
        """
        Get open orders.
        
        Args:
            symbol: Optional symbol filter
            
        Returns:
            list: List of open orders
        """
        try:
            if not self.connected:
                raise Exception("Not connected to Binance API")
            
            params = {}
            if symbol:
                params['symbol'] = symbol.upper()
            
            orders = self.client.futures_get_open_orders(**params)
            self.logger.info(f"Retrieved {len(orders)} open orders")
            return orders
            
        except BinanceAPIException as e:
            self.logger.error(f"Binance API Error getting open orders: {e.message}")
            raise e
        except Exception as e:
            self.logger.error(f"Error getting open orders: {str(e)}")
            raise e
    
    def get_order_history(self, symbol: str = None, limit: int = 10) -> list:
        """
        Get order history.
        
        Args:
            symbol: Optional symbol filter
            limit: Number of orders to retrieve
            
        Returns:
            list: List of historical orders
        """
        try:
            if not self.connected:
                raise Exception("Not connected to Binance API")
            
            params = {'limit': limit}
            if symbol:
                params['symbol'] = symbol.upper()
            
            orders = self.client.futures_get_all_orders(**params)
            self.logger.info(f"Retrieved {len(orders)} historical orders")
            return orders
            
        except BinanceAPIException as e:
            self.logger.error(f"Binance API Error getting order history: {e.message}")
            raise e
        except Exception as e:
            self.logger.error(f"Error getting order history: {str(e)}")
            raise e
    
    def cancel_order(self, symbol: str, order_id: int) -> dict:
        """
        Cancel an order.
        
        Args:
            symbol: Trading symbol
            order_id: Order ID to cancel
            
        Returns:
            dict: Cancellation response from Binance API
        """
        try:
            if not self.connected:
                raise Exception("Not connected to Binance API")
            
            if not validate_symbol(symbol):
                raise ValueError(f"Invalid symbol: {symbol}")
            
            result = self.client.futures_cancel_order(
                symbol=symbol.upper(),
                orderId=order_id
            )
            
            self.logger.info(f"Order {order_id} cancelled for {symbol}")
            return result
            
        except BinanceAPIException as e:
            self.logger.error(f"Binance API Error cancelling order: {e.message}")
            raise e
        except Exception as e:
            self.logger.error(f"Error cancelling order: {str(e)}")
            raise e
    
    def get_symbol_info(self, symbol: str) -> dict:
        """
        Get symbol information.
        
        Args:
            symbol: Trading symbol
            
        Returns:
            dict: Symbol information
        """
        try:
            if not self.connected:
                raise Exception("Not connected to Binance API")
            
            exchange_info = self.client.futures_exchange_info()
            for symbol_info in exchange_info['symbols']:
                if symbol_info['symbol'] == symbol.upper():
                    return symbol_info
            
            raise ValueError(f"Symbol {symbol} not found")
            
        except BinanceAPIException as e:
            self.logger.error(f"Binance API Error getting symbol info: {e.message}")
            raise e
        except Exception as e:
            self.logger.error(f"Error getting symbol info: {str(e)}")
            raise e

def display_main_menu():
    """Display the main menu."""
    console.print("\n" + "="*60)
    console.print(Panel.fit("🚀 Binance Futures Testnet Trading Bot", style="bold blue"))
    console.print("="*60)
    
    menu_table = Table(show_header=False, box=None)
    menu_table.add_column("Option", style="cyan", width=8)
    menu_table.add_column("Description", style="white")
    
    menu_table.add_row("1", "Place Market Order")
    menu_table.add_row("2", "Place Limit Order")
    menu_table.add_row("3", "Place Stop-Limit Order")
    menu_table.add_row("4", "View Account Info")
    menu_table.add_row("5", "View Open Orders")
    menu_table.add_row("6", "View Order History")
    menu_table.add_row("7", "Cancel Order")
    menu_table.add_row("8", "Get Symbol Info")
    menu_table.add_row("0", "Exit")
    
    console.print(menu_table)
    console.print("="*60)

def main():
    """Main function to run the trading bot CLI."""
    try:
        # Initialize bot
        bot = BinanceFuturesBot()
        
        if not bot.connected:
            display_error_message("Failed to connect to Binance Futures Testnet. Please check your API keys.")
            return
        
        while True:
            display_main_menu()
            
            choice = Prompt.ask("\nSelect an option", choices=["0", "1", "2", "3", "4", "5", "6", "7", "8"])
            
            if choice == "0":
                display_info_message("Thank you for using the Binance Futures Testnet Trading Bot!")
                break
            
            elif choice == "1":  # Market Order
                try:
                    symbol = get_user_input("Enter symbol (e.g., BTCUSDT)", validate_symbol)
                    if not symbol:
                        continue
                    
                    side = get_user_input("Enter side (BUY/SELL)", validate_side)
                    if not side:
                        continue
                    
                    quantity = float(get_user_input("Enter quantity", validate_quantity))
                    
                    order = bot.place_market_order(symbol, side, quantity)
                    display_success_message("Market order placed successfully!")
                    console.print(format_order_response(order))
                    
                except Exception as e:
                    display_error_message(f"Error placing market order: {str(e)}")
            
            elif choice == "2":  # Limit Order
                try:
                    symbol = get_user_input("Enter symbol (e.g., BTCUSDT)", validate_symbol)
                    if not symbol:
                        continue
                    
                    side = get_user_input("Enter side (BUY/SELL)", validate_side)
                    if not side:
                        continue
                    
                    quantity = float(get_user_input("Enter quantity", validate_quantity))
                    price = float(get_user_input("Enter price", validate_price))
                    
                    order = bot.place_limit_order(symbol, side, quantity, price)
                    display_success_message("Limit order placed successfully!")
                    console.print(format_order_response(order))
                    
                except Exception as e:
                    display_error_message(f"Error placing limit order: {str(e)}")
            
            elif choice == "3":  # Stop-Limit Order
                try:
                    symbol = get_user_input("Enter symbol (e.g., BTCUSDT)", validate_symbol)
                    if not symbol:
                        continue
                    
                    side = get_user_input("Enter side (BUY/SELL)", validate_side)
                    if not side:
                        continue
                    
                    quantity = float(get_user_input("Enter quantity", validate_quantity))
                    price = float(get_user_input("Enter price", validate_price))
                    stop_price = float(get_user_input("Enter stop price", validate_price))
                    
                    order = bot.place_stop_limit_order(symbol, side, quantity, price, stop_price)
                    display_success_message("Stop-limit order placed successfully!")
                    console.print(format_order_response(order))
                    
                except Exception as e:
                    display_error_message(f"Error placing stop-limit order: {str(e)}")
            
            elif choice == "4":  # Account Info
                try:
                    account_info = bot.get_account_info()
                    console.print(Panel(format_balance(account_info), title="Account Information"))
                    
                except Exception as e:
                    display_error_message(f"Error getting account info: {str(e)}")
            
            elif choice == "5":  # Open Orders
                try:
                    symbol = get_user_input("Enter symbol (optional, press Enter to skip)", 
                                          lambda x: True if not x else validate_symbol(x))
                    orders = bot.get_open_orders(symbol if symbol else None)
                    display_order_table(orders)
                    
                except Exception as e:
                    display_error_message(f"Error getting open orders: {str(e)}")
            
            elif choice == "6":  # Order History
                try:
                    symbol = get_user_input("Enter symbol (optional, press Enter to skip)", 
                                          lambda x: True if not x else validate_symbol(x))
                    limit = int(get_user_input("Enter number of orders to retrieve (default: 10)", 
                                             lambda x: True if not x else x.isdigit()))
                    orders = bot.get_order_history(symbol if symbol else None, limit or 10)
                    display_order_table(orders)
                    
                except Exception as e:
                    display_error_message(f"Error getting order history: {str(e)}")
            
            elif choice == "7":  # Cancel Order
                try:
                    symbol = get_user_input("Enter symbol", validate_symbol)
                    if not symbol:
                        continue
                    
                    order_id = int(get_user_input("Enter order ID"))
                    result = bot.cancel_order(symbol, order_id)
                    display_success_message(f"Order {order_id} cancelled successfully!")
                    console.print(format_order_response(result))
                    
                except Exception as e:
                    display_error_message(f"Error cancelling order: {str(e)}")
            
            elif choice == "8":  # Symbol Info
                try:
                    symbol = get_user_input("Enter symbol", validate_symbol)
                    if not symbol:
                        continue
                    
                    symbol_info = bot.get_symbol_info(symbol)
                    console.print(Panel(str(symbol_info), title=f"Symbol Information: {symbol}"))
                    
                except Exception as e:
                    display_error_message(f"Error getting symbol info: {str(e)}")
            
            # Wait for user input before showing menu again
            Prompt.ask("\nPress Enter to continue...")
    
    except KeyboardInterrupt:
        display_info_message("Bot stopped by user.")
    except Exception as e:
        display_error_message(f"Unexpected error: {str(e)}")

if __name__ == "__main__":
    main()
