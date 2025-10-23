"""
Simplified Binance Futures Testnet Trading Bot Demo
This version works without the binance library for demonstration purposes.
"""

import sys
import os
from datetime import datetime
from typing import Optional, Union
import json

# Try to import optional dependencies
try:
    from dotenv import load_dotenv
    DOTENV_AVAILABLE = True
except ImportError:
    DOTENV_AVAILABLE = False
    print("Warning: python-dotenv not available. Using environment variables directly.")

try:
    from rich.console import Console
    from rich.table import Table
    from rich.panel import Panel
    from rich.prompt import Prompt, Confirm
    RICH_AVAILABLE = True
except ImportError:
    RICH_AVAILABLE = False
    print("Warning: rich not available. Using basic console output.")

# Setup console
if RICH_AVAILABLE:
    console = Console()
else:
    console = None

class MockBinanceClient:
    """Mock Binance client for demonstration purposes."""
    
    def __init__(self, api_key: str, api_secret: str):
        self.api_key = api_key
        self.api_secret = api_secret
        self.FUTURES_URL = "https://testnet.binancefuture.com"
        self.orders = []
        self.order_counter = 1000
        
        # Add some sample orders for demonstration
        self._add_sample_orders()
    
    def _add_sample_orders(self):
        """Add some sample orders for demonstration."""
        sample_orders = [
            {
                'orderId': 1001,
                'symbol': 'BTCUSDT',
                'side': 'BUY',
                'type': 'LIMIT',
                'quantity': '0.001',
                'price': '45000.00',
                'stopPrice': '0',
                'timeInForce': 'GTC',
                'status': 'NEW',
                'time': int(datetime.now().timestamp() * 1000) - 3600000,  # 1 hour ago
                'origQty': '0.001'
            },
            {
                'orderId': 1002,
                'symbol': 'ETHUSDT',
                'side': 'SELL',
                'type': 'MARKET',
                'quantity': '0.1',
                'price': '0',
                'stopPrice': '0',
                'timeInForce': 'GTC',
                'status': 'FILLED',
                'time': int(datetime.now().timestamp() * 1000) - 7200000,  # 2 hours ago
                'origQty': '0.1'
            },
            {
                'orderId': 1003,
                'symbol': 'BNBUSDT',
                'side': 'BUY',
                'type': 'LIMIT',
                'quantity': '1.0',
                'price': '300.00',
                'stopPrice': '0',
                'timeInForce': 'GTC',
                'status': 'CANCELED',
                'time': int(datetime.now().timestamp() * 1000) - 10800000,  # 3 hours ago
                'origQty': '1.0'
            }
        ]
        self.orders.extend(sample_orders)
    
    def futures_account(self):
        """Mock account info."""
        return {
            'totalWalletBalance': '10000.00000000',
            'totalUnrealizedProfit': '0.00000000',
            'totalMarginBalance': '10000.00000000',
            'totalPositionInitialMargin': '0.00000000',
            'totalOpenOrderInitialMargin': '0.00000000',
            'totalCrossWalletBalance': '10000.00000000',
            'totalCrossUnPnl': '0.00000000',
            'availableBalance': '10000.00000000',
            'maxWithdrawAmount': '10000.00000000',
            'assets': [
                {
                    'asset': 'USDT',
                    'walletBalance': '10000.00000000',
                    'unrealizedProfit': '0.00000000',
                    'marginBalance': '10000.00000000',
                    'maintMargin': '0.00000000',
                    'initialMargin': '0.00000000',
                    'positionInitialMargin': '0.00000000',
                    'openOrderInitialMargin': '0.00000000',
                    'crossWalletBalance': '10000.00000000',
                    'crossUnPnl': '0.00000000',
                    'availableBalance': '10000.00000000',
                    'maxWithdrawAmount': '10000.00000000'
                }
            ]
        }
    
    def futures_create_order(self, symbol: str, side: str, type: str, quantity: float, price: float = None, stopPrice: float = None, timeInForce: str = 'GTC'):
        """Mock order creation."""
        order_id = self.order_counter
        self.order_counter += 1
        
        order = {
            'orderId': order_id,
            'symbol': symbol,
            'side': side,
            'type': type,
            'quantity': str(quantity),
            'price': str(price) if price else '0',
            'stopPrice': str(stopPrice) if stopPrice else '0',
            'timeInForce': timeInForce,
            'status': 'NEW',
            'time': int(datetime.now().timestamp() * 1000),
            'origQty': str(quantity)
        }
        
        self.orders.append(order)
        return order
    
    def futures_get_open_orders(self, symbol: str = None):
        """Mock open orders."""
        if symbol:
            return [order for order in self.orders if order['symbol'] == symbol and order['status'] == 'NEW']
        return [order for order in self.orders if order['status'] == 'NEW']
    
    def futures_get_all_orders(self, symbol: str = None, limit: int = 10):
        """Mock order history."""
        if symbol:
            filtered_orders = [order for order in self.orders if order['symbol'] == symbol]
        else:
            filtered_orders = self.orders
        
        return filtered_orders[-limit:] if limit else filtered_orders
    
    def futures_cancel_order(self, symbol: str, orderId: int):
        """Mock order cancellation."""
        for order in self.orders:
            if order['orderId'] == orderId and order['symbol'] == symbol:
                order['status'] = 'CANCELED'
                return order
        raise Exception(f"Order {orderId} not found")

class SimpleTradingBot:
    """Simplified trading bot for demonstration."""
    
    def __init__(self):
        self.logger = self._setup_logging()
        self.client = None
        self.connected = False
        
        # Load environment variables
        if DOTENV_AVAILABLE:
            load_dotenv()
        
        self._connect()
    
    def _setup_logging(self):
        """Setup basic logging."""
        import logging
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(levelname)s - %(message)s'
        )
        return logging.getLogger('trading_bot')
    
    def _connect(self) -> bool:
        """Connect to mock Binance API."""
        try:
            api_key = os.getenv("BINANCE_API_KEY")
            api_secret = os.getenv("BINANCE_API_SECRET", "mock_secret")
            
            if not api_key:
                self._print_error("API key not found in environment variables!")
                return False
            
            # Use mock client for demonstration
            self.client = MockBinanceClient(api_key, api_secret)
            self.connected = True
            
            self._print_success("Successfully connected to Binance Futures Testnet (Mock Mode)!")
            self.logger.info("Connected to mock Binance API")
            
            return True
            
        except Exception as e:
            self._print_error(f"Connection Error: {str(e)}")
            return False
    
    def place_market_order(self, symbol: str, side: str, quantity: float) -> dict:
        """Place a market order."""
        try:
            if not self.connected:
                raise Exception("Not connected to API")
            
            # Basic validation
            if not symbol or not side or quantity <= 0:
                raise ValueError("Invalid parameters")
            
            order = self.client.futures_create_order(
                symbol=symbol.upper(),
                side=side.upper(),
                type='MARKET',
                quantity=quantity
            )
            
            self.logger.info(f"Market order placed: {symbol} {side} {quantity}")
            return order
            
        except Exception as e:
            self.logger.error(f"Error placing market order: {str(e)}")
            raise e
    
    def place_limit_order(self, symbol: str, side: str, quantity: float, price: float) -> dict:
        """Place a limit order."""
        try:
            if not self.connected:
                raise Exception("Not connected to API")
            
            # Basic validation
            if not symbol or not side or quantity <= 0 or price <= 0:
                raise ValueError("Invalid parameters")
            
            order = self.client.futures_create_order(
                symbol=symbol.upper(),
                side=side.upper(),
                type='LIMIT',
                quantity=quantity,
                price=price
            )
            
            self.logger.info(f"Limit order placed: {symbol} {side} {quantity} @ {price}")
            return order
            
        except Exception as e:
            self.logger.error(f"Error placing limit order: {str(e)}")
            raise e
    
    def get_account_info(self) -> dict:
        """Get account information."""
        try:
            if not self.connected:
                raise Exception("Not connected to API")
            
            account_info = self.client.futures_account()
            self.logger.info("Account info retrieved")
            return account_info
            
        except Exception as e:
            self.logger.error(f"Error getting account info: {str(e)}")
            raise e
    
    def get_open_orders(self, symbol: str = None) -> list:
        """Get open orders."""
        try:
            if not self.connected:
                raise Exception("Not connected to API")
            
            orders = self.client.futures_get_open_orders(symbol)
            self.logger.info(f"Retrieved {len(orders)} open orders")
            return orders
            
        except Exception as e:
            self.logger.error(f"Error getting open orders: {str(e)}")
            raise e
    
    def get_order_history(self, symbol: str = None, limit: int = 10) -> list:
        """Get order history."""
        try:
            if not self.connected:
                raise Exception("Not connected to API")
            
            orders = self.client.futures_get_all_orders(symbol, limit)
            self.logger.info(f"Retrieved {len(orders)} historical orders")
            return orders
            
        except Exception as e:
            self.logger.error(f"Error getting order history: {str(e)}")
            raise e
    
    def cancel_order(self, symbol: str, order_id: int) -> dict:
        """Cancel an order."""
        try:
            if not self.connected:
                raise Exception("Not connected to API")
            
            result = self.client.futures_cancel_order(symbol, order_id)
            self.logger.info(f"Order {order_id} cancelled")
            return result
            
        except Exception as e:
            self.logger.error(f"Error cancelling order: {str(e)}")
            raise e
    
    def _print_success(self, message: str):
        """Print success message."""
        if RICH_AVAILABLE:
            console.print(Panel(message, title="✅ Success", border_style="green"))
        else:
            print(f"✅ SUCCESS: {message}")
    
    def _print_error(self, message: str):
        """Print error message."""
        if RICH_AVAILABLE:
            console.print(Panel(message, title="❌ Error", border_style="red"))
        else:
            print(f"❌ ERROR: {message}")
    
    def _print_info(self, message: str):
        """Print info message."""
        if RICH_AVAILABLE:
            console.print(Panel(message, title="ℹ️ Info", border_style="blue"))
        else:
            print(f"ℹ️ INFO: {message}")

def display_main_menu():
    """Display the main menu."""
    if RICH_AVAILABLE:
        console.print("\n" + "="*60)
        console.print(Panel.fit("🚀 Binance Futures Testnet Trading Bot (Demo Mode)", style="bold blue"))
        console.print("="*60)
        
        menu_table = Table(show_header=False, box=None)
        menu_table.add_column("Option", style="cyan", width=8)
        menu_table.add_column("Description", style="white")
        
        menu_table.add_row("1", "Place Market Order")
        menu_table.add_row("2", "Place Limit Order")
        menu_table.add_row("3", "View Account Info")
        menu_table.add_row("4", "View Open Orders")
        menu_table.add_row("5", "View Order History")
        menu_table.add_row("6", "Cancel Order")
        menu_table.add_row("0", "Exit")
        
        console.print(menu_table)
        console.print("="*60)
    else:
        print("\n" + "="*60)
        print("🚀 Binance Futures Testnet Trading Bot (Demo Mode)")
        print("="*60)
        print("1. Place Market Order")
        print("2. Place Limit Order")
        print("3. View Account Info")
        print("4. View Open Orders")
        print("5. View Order History")
        print("6. Cancel Order")
        print("0. Exit")
        print("="*60)

def format_order_response(order_data: dict) -> str:
    """Format order response for display."""
    if not order_data:
        return "No order data received"
    
    info = f"""
Order ID: {order_data.get('orderId', 'N/A')}
Symbol: {order_data.get('symbol', 'N/A')}
Side: {order_data.get('side', 'N/A')}
Type: {order_data.get('type', 'N/A')}
Quantity: {order_data.get('origQty', 'N/A')}
Price: {order_data.get('price', 'N/A')}
Status: {order_data.get('status', 'N/A')}
Time: {datetime.fromtimestamp(order_data.get('time', 0) / 1000) if order_data.get('time') else 'N/A'}
    """
    return info.strip()

def main():
    """Main function to run the trading bot CLI."""
    try:
        # Initialize bot
        bot = SimpleTradingBot()
        
        if not bot.connected:
            bot._print_error("Failed to connect. Please check your API keys.")
            return
        
        while True:
            display_main_menu()
            
            if RICH_AVAILABLE:
                choice = Prompt.ask("\nSelect an option", choices=["0", "1", "2", "3", "4", "5", "6"])
            else:
                choice = input("\nSelect an option (0-6): ").strip()
            
            if choice == "0":
                bot._print_info("Thank you for using the Binance Futures Testnet Trading Bot!")
                break
            
            elif choice == "1":  # Market Order
                try:
                    symbol = input("Enter symbol (e.g., BTCUSDT): ").strip().upper()
                    side = input("Enter side (BUY/SELL): ").strip().upper()
                    quantity = float(input("Enter quantity: "))
                    
                    order = bot.place_market_order(symbol, side, quantity)
                    bot._print_success("Market order placed successfully!")
                    print(format_order_response(order))
                    
                except Exception as e:
                    bot._print_error(f"Error placing market order: {str(e)}")
            
            elif choice == "2":  # Limit Order
                try:
                    symbol = input("Enter symbol (e.g., BTCUSDT): ").strip().upper()
                    side = input("Enter side (BUY/SELL): ").strip().upper()
                    quantity = float(input("Enter quantity: "))
                    price = float(input("Enter price: "))
                    
                    order = bot.place_limit_order(symbol, side, quantity, price)
                    bot._print_success("Limit order placed successfully!")
                    print(format_order_response(order))
                    
                except Exception as e:
                    bot._print_error(f"Error placing limit order: {str(e)}")
            
            elif choice == "3":  # Account Info
                try:
                    account_info = bot.get_account_info()
                    print("\nAccount Information:")
                    print(f"Total Wallet Balance: {account_info.get('totalWalletBalance', 'N/A')}")
                    print(f"Available Balance: {account_info.get('availableBalance', 'N/A')}")
                    print(f"Total Cross Wallet Balance: {account_info.get('totalCrossWalletBalance', 'N/A')}")
                    
                except Exception as e:
                    bot._print_error(f"Error getting account info: {str(e)}")
            
            elif choice == "4":  # Open Orders
                try:
                    symbol = input("Enter symbol (optional, press Enter to skip): ").strip().upper()
                    orders = bot.get_open_orders(symbol if symbol else None)
                    
                    if orders:
                        print(f"\nOpen Orders ({len(orders)} found):")
                        for order in orders:
                            print(f"ID: {order['orderId']}, Symbol: {order['symbol']}, Side: {order['side']}, Qty: {order['origQty']}, Price: {order['price']}")
                    else:
                        print("No open orders found.")
                    
                except Exception as e:
                    bot._print_error(f"Error getting open orders: {str(e)}")
            
            elif choice == "5":  # Order History
                try:
                    symbol = input("Enter symbol (optional, press Enter to skip): ").strip().upper()
                    limit = input("Enter number of orders to retrieve (default: 10): ").strip()
                    limit = int(limit) if limit.isdigit() else 10
                    
                    orders = bot.get_order_history(symbol if symbol else None, limit)
                    
                    if orders:
                        print(f"\nOrder History ({len(orders)} found):")
                        for order in orders:
                            print(f"ID: {order['orderId']}, Symbol: {order['symbol']}, Side: {order['side']}, Qty: {order['origQty']}, Price: {order['price']}, Status: {order['status']}")
                    else:
                        print("No order history found.")
                    
                except Exception as e:
                    bot._print_error(f"Error getting order history: {str(e)}")
            
            elif choice == "6":  # Cancel Order
                try:
                    symbol = input("Enter symbol: ").strip().upper()
                    order_id = int(input("Enter order ID: "))
                    
                    result = bot.cancel_order(symbol, order_id)
                    bot._print_success(f"Order {order_id} cancelled successfully!")
                    print(format_order_response(result))
                    
                except Exception as e:
                    bot._print_error(f"Error cancelling order: {str(e)}")
            
            # Wait for user input before showing menu again
            input("\nPress Enter to continue...")
    
    except KeyboardInterrupt:
        print("\nBot stopped by user.")
    except Exception as e:
        print(f"Unexpected error: {str(e)}")

if __name__ == "__main__":
    main()
