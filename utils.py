"""
Utility functions for the Binance Futures Testnet Trading Bot.
Includes logging setup, input validation, and helper functions.
"""

import logging
import os
from datetime import datetime
from typing import Optional, Union
import re
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.text import Text

console = Console()

def setup_logging(log_level: str = "INFO", log_file: str = "logs/trading_bot.log") -> logging.Logger:
    """
    Set up logging configuration for the trading bot.
    
    Args:
        log_level: Logging level (DEBUG, INFO, WARNING, ERROR, CRITICAL)
        log_file: Path to log file
        
    Returns:
        logging.Logger: Configured logger instance
    """
    # Create logs directory if it doesn't exist
    os.makedirs(os.path.dirname(log_file), exist_ok=True)
    
    # Configure logging
    logging.basicConfig(
        level=getattr(logging, log_level.upper()),
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler(log_file),
            logging.StreamHandler()
        ]
    )
    
    logger = logging.getLogger('trading_bot')
    return logger

def validate_symbol(symbol: str) -> bool:
    """
    Validate trading symbol format.
    
    Args:
        symbol: Trading symbol (e.g., 'BTCUSDT')
        
    Returns:
        bool: True if valid, False otherwise
    """
    if not symbol or not isinstance(symbol, str):
        return False
    
    # Basic symbol validation (should be uppercase, alphanumeric, 6-12 chars)
    pattern = r'^[A-Z0-9]{6,12}$'
    return bool(re.match(pattern, symbol.upper()))

def validate_side(side: str) -> bool:
    """
    Validate order side.
    
    Args:
        side: Order side ('BUY' or 'SELL')
        
    Returns:
        bool: True if valid, False otherwise
    """
    return side.upper() in ['BUY', 'SELL']

def validate_quantity(quantity: Union[str, float, int]) -> bool:
    """
    Validate order quantity.
    
    Args:
        quantity: Order quantity
        
    Returns:
        bool: True if valid, False otherwise
    """
    try:
        qty = float(quantity)
        return qty > 0
    except (ValueError, TypeError):
        return False

def validate_price(price: Union[str, float, int]) -> bool:
    """
    Validate order price.
    
    Args:
        price: Order price
        
    Returns:
        bool: True if valid, False otherwise
    """
    try:
        prc = float(price)
        return prc > 0
    except (ValueError, TypeError):
        return False

def format_order_response(order_data: dict) -> str:
    """
    Format order response data for display.
    
    Args:
        order_data: Order response from Binance API
        
    Returns:
        str: Formatted order information
    """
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

def display_order_table(orders: list) -> None:
    """
    Display orders in a formatted table.
    
    Args:
        orders: List of order dictionaries
    """
    if not orders:
        console.print("[yellow]No orders to display[/yellow]")
        return
    
    table = Table(title="Recent Orders")
    table.add_column("Order ID", style="cyan")
    table.add_column("Symbol", style="magenta")
    table.add_column("Side", style="green")
    table.add_column("Type", style="blue")
    table.add_column("Quantity", style="yellow")
    table.add_column("Price", style="red")
    table.add_column("Status", style="white")
    
    for order in orders[-10:]:  # Show last 10 orders
        table.add_row(
            str(order.get('orderId', 'N/A')),
            order.get('symbol', 'N/A'),
            order.get('side', 'N/A'),
            order.get('type', 'N/A'),
            order.get('origQty', 'N/A'),
            order.get('price', 'N/A'),
            order.get('status', 'N/A')
        )
    
    console.print(table)

def display_success_message(message: str) -> None:
    """Display success message with green styling."""
    console.print(Panel(message, title="✅ Success", border_style="green"))

def display_error_message(message: str) -> None:
    """Display error message with red styling."""
    console.print(Panel(message, title="❌ Error", border_style="red"))

def display_warning_message(message: str) -> None:
    """Display warning message with yellow styling."""
    console.print(Panel(message, title="⚠️ Warning", border_style="yellow"))

def display_info_message(message: str) -> None:
    """Display info message with blue styling."""
    console.print(Panel(message, title="ℹ️ Info", border_style="blue"))

def get_user_input(prompt: str, validator=None) -> str:
    """
    Get user input with optional validation.
    
    Args:
        prompt: Input prompt
        validator: Optional validation function
        
    Returns:
        str: User input
    """
    while True:
        try:
            user_input = input(f"{prompt}: ").strip()
            if validator and not validator(user_input):
                console.print("[red]Invalid input. Please try again.[/red]")
                continue
            return user_input
        except KeyboardInterrupt:
            console.print("\n[yellow]Operation cancelled by user.[/yellow]")
            return ""
        except EOFError:
            return ""

def format_balance(balance_data: dict) -> str:
    """
    Format account balance for display.
    
    Args:
        balance_data: Balance data from Binance API
        
    Returns:
        str: Formatted balance information
    """
    if not balance_data:
        return "No balance data available"
    
    info = f"""
Asset: {balance_data.get('asset', 'N/A')}
Balance: {balance_data.get('balance', 'N/A')}
Available Balance: {balance_data.get('availableBalance', 'N/A')}
Cross Wallet Balance: {balance_data.get('crossWalletBalance', 'N/A')}
Cross UnPnl: {balance_data.get('crossUnPnl', 'N/A')}
Available Without Borrow: {balance_data.get('availableWithoutBorrow', 'N/A')}
    """
    return info.strip()
