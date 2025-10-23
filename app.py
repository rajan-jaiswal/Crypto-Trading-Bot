"""
Flask Web Application for Binance Futures Testnet Trading Bot
Modern web frontend with real-time trading capabilities.
"""

from flask import Flask, render_template, request, jsonify, session
import os
import json
from datetime import datetime
from typing import Optional, Dict, Any
import logging

# Try to import the trading bot - prefer demo bot for web interface
try:
    from bot_demo import SimpleTradingBot as BinanceFuturesBot
    BOT_AVAILABLE = True
    print("Using demo bot for web interface")
except ImportError:
    try:
        from bot import BinanceFuturesBot
        BOT_AVAILABLE = True
        print("Using real bot for web interface")
    except ImportError:
        BOT_AVAILABLE = False
        print("Warning: No trading bot available")

app = Flask(__name__)
app.secret_key = 'your-secret-key-change-this-in-production'

# Add CORS headers to prevent cross-origin issues
@app.after_request
def after_request(response):
    response.headers.add('Access-Control-Allow-Origin', '*')
    response.headers.add('Access-Control-Allow-Headers', 'Content-Type,Authorization')
    response.headers.add('Access-Control-Allow-Methods', 'GET,PUT,POST,DELETE,OPTIONS')
    return response

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Global bot instance
bot_instance = None

def get_bot():
    """Get or create bot instance."""
    global bot_instance
    if bot_instance is None and BOT_AVAILABLE:
        try:
            bot_instance = BinanceFuturesBot()
            logger.info(f"Bot initialized: {type(bot_instance)}")
            logger.info(f"Bot connected: {bot_instance.connected}")
            if hasattr(bot_instance, 'client') and hasattr(bot_instance.client, 'orders'):
                logger.info(f"Orders count: {len(bot_instance.client.orders)}")
            if not bot_instance.connected:
                logger.error("Bot failed to connect")
                bot_instance = None
        except Exception as e:
            logger.error(f"Failed to initialize bot: {e}")
            bot_instance = None
    return bot_instance

@app.route('/')
def index():
    """Main dashboard page."""
    bot = get_bot()
    return render_template('index.html', bot_connected=bot is not None)

@app.route('/favicon.ico')
def favicon():
    """Serve favicon to prevent 404 errors."""
    try:
        return app.send_static_file('favicon.svg')
    except:
        # Return a simple response if favicon not found
        return '', 204

@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors."""
    return jsonify({'error': 'Not found'}), 404

@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors."""
    return jsonify({'error': 'Internal server error'}), 500

@app.route('/api/status')
def api_status():
    """Get bot connection status."""
    bot = get_bot()
    return jsonify({
        'connected': bot is not None,
        'mode': 'demo' if bot and 'SimpleTradingBot' in str(type(bot)) else 'live',
        'bot_available': BOT_AVAILABLE,
        'bot_instance': bot is not None
    })

@app.route('/api/debug')
def api_debug():
    """Debug endpoint to check bot status."""
    bot = get_bot()
    debug_info = {
        'bot_available': BOT_AVAILABLE,
        'bot_instance_exists': bot is not None,
        'bot_connected': bot.connected if bot else False,
        'bot_type': str(type(bot)) if bot else None,
        'orders_count': len(bot.client.orders) if bot and hasattr(bot, 'client') and hasattr(bot.client, 'orders') else 0
    }
    return jsonify(debug_info)

@app.route('/api/account')
def api_account():
    """Get account information."""
    bot = get_bot()
    if not bot:
        return jsonify({'error': 'Bot not connected'}), 500
    
    try:
        account_info = bot.get_account_info()
        return jsonify(account_info)
    except Exception as e:
        logger.error(f"Error getting account info: {e}")
        return jsonify({'error': str(e)}), 500

@app.route('/api/orders/open')
def api_open_orders():
    """Get open orders."""
    bot = get_bot()
    if not bot:
        logger.error("Bot not connected for open orders request")
        return jsonify({'error': 'Bot not connected'}), 500
    
    try:
        symbol = request.args.get('symbol', None)
        orders = bot.get_open_orders(symbol)
        logger.info(f"Retrieved {len(orders)} open orders")
        return jsonify(orders)
    except Exception as e:
        logger.error(f"Error getting open orders: {e}")
        return jsonify({'error': f'Failed to load open orders: {str(e)}'}), 500

@app.route('/api/orders/history')
def api_order_history():
    """Get order history."""
    bot = get_bot()
    if not bot:
        logger.error("Bot not connected for order history request")
        return jsonify({'error': 'Bot not connected'}), 500
    
    try:
        symbol = request.args.get('symbol', None)
        limit = int(request.args.get('limit', 10))
        
        logger.info(f"Getting order history - symbol: {symbol}, limit: {limit}")
        logger.info(f"Bot type: {type(bot)}")
        logger.info(f"Bot connected: {bot.connected}")
        
        if hasattr(bot, 'client') and hasattr(bot.client, 'orders'):
            logger.info(f"Client orders count: {len(bot.client.orders)}")
        
        orders = bot.get_order_history(symbol, limit)
        logger.info(f"Retrieved {len(orders)} historical orders")
        
        if not orders:
            logger.warning("No orders returned from get_order_history")
            return jsonify([])  # Return empty list instead of empty dict
        
        return jsonify(orders)
    except Exception as e:
        logger.error(f"Error getting order history: {e}")
        return jsonify({'error': f'Failed to load order history: {str(e)}'}), 500

@app.route('/api/orders/market', methods=['POST'])
def api_market_order():
    """Place market order."""
    bot = get_bot()
    if not bot:
        return jsonify({'error': 'Bot not connected'}), 500
    
    try:
        data = request.get_json()
        symbol = data.get('symbol', '').upper()
        side = data.get('side', '').upper()
        quantity = float(data.get('quantity', 0))
        
        if not symbol or not side or quantity <= 0:
            return jsonify({'error': 'Invalid parameters'}), 400
        
        order = bot.place_market_order(symbol, side, quantity)
        return jsonify(order)
    except Exception as e:
        logger.error(f"Error placing market order: {e}")
        return jsonify({'error': str(e)}), 500

@app.route('/api/orders/limit', methods=['POST'])
def api_limit_order():
    """Place limit order."""
    bot = get_bot()
    if not bot:
        return jsonify({'error': 'Bot not connected'}), 500
    
    try:
        data = request.get_json()
        symbol = data.get('symbol', '').upper()
        side = data.get('side', '').upper()
        quantity = float(data.get('quantity', 0))
        price = float(data.get('price', 0))
        
        if not symbol or not side or quantity <= 0 or price <= 0:
            return jsonify({'error': 'Invalid parameters'}), 400
        
        order = bot.place_limit_order(symbol, side, quantity, price)
        return jsonify(order)
    except Exception as e:
        logger.error(f"Error placing limit order: {e}")
        return jsonify({'error': str(e)}), 500

@app.route('/api/orders/cancel', methods=['POST'])
def api_cancel_order():
    """Cancel order."""
    bot = get_bot()
    if not bot:
        return jsonify({'error': 'Bot not connected'}), 500
    
    try:
        data = request.get_json()
        symbol = data.get('symbol', '').upper()
        order_id = int(data.get('orderId', 0))
        
        if not symbol or order_id <= 0:
            return jsonify({'error': 'Invalid parameters'}), 400
        
        result = bot.cancel_order(symbol, order_id)
        return jsonify(result)
    except Exception as e:
        logger.error(f"Error cancelling order: {e}")
        return jsonify({'error': str(e)}), 500

@app.route('/api/symbols')
def api_symbols():
    """Get available trading symbols."""
    # Common trading pairs
    symbols = [
        'BTCUSDT', 'ETHUSDT', 'BNBUSDT', 'ADAUSDT', 'SOLUSDT',
        'XRPUSDT', 'DOTUSDT', 'DOGEUSDT', 'AVAXUSDT', 'MATICUSDT',
        'LINKUSDT', 'UNIUSDT', 'LTCUSDT', 'BCHUSDT', 'ATOMUSDT'
    ]
    return jsonify(symbols)

if __name__ == '__main__':
    print("🚀 Starting Binance Futures Testnet Trading Bot Web Interface")
    print("=" * 60)
    
    if not BOT_AVAILABLE:
        print("❌ Warning: Trading bot not available. Please check your setup.")
    else:
        print("✅ Trading bot loaded successfully")
    
    print("🌐 Web interface will be available at: http://localhost:5000")
    print("=" * 60)
    
    app.run(debug=False, host='0.0.0.0', port=5000)
