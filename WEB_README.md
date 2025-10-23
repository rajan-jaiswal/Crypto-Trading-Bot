# 🌐 Binance Futures Testnet Trading Bot - Web Interface

A modern, responsive web interface for your Binance Futures Testnet Trading Bot with real-time trading capabilities.

## 🚀 Quick Start

### 1. Start the Web Server
```bash
python app.py
```

### 2. Open Your Browser
Navigate to: **http://localhost:5000**

## ✨ Features

### 🎨 **Modern Web Interface**
- **Responsive Design**: Works perfectly on desktop, tablet, and mobile
- **Real-time Updates**: Auto-refreshes account info and orders every 30 seconds
- **Beautiful UI**: Modern design with smooth animations and transitions
- **Dark/Light Theme**: Clean, professional appearance

### 📊 **Dashboard**
- **Account Balance**: Real-time wallet balance display
- **Quick Stats**: Total balance, open orders count, unrealized P&L
- **Connection Status**: Live connection indicator
- **Auto-refresh**: Keeps data up-to-date automatically

### 💹 **Trading Interface**
- **Market Orders**: Place instant buy/sell orders
- **Limit Orders**: Set specific price levels
- **Symbol Selection**: Dropdown with popular trading pairs
- **Form Validation**: Prevents invalid orders
- **Real-time Feedback**: Instant success/error notifications

### 📋 **Order Management**
- **Open Orders**: View and cancel active orders
- **Order History**: Review past trades
- **Order Details**: Complete order information display
- **Cancel Orders**: One-click order cancellation

### 🔧 **Technical Features**
- **REST API**: Clean API endpoints for all operations
- **Error Handling**: Comprehensive error management
- **Loading States**: Visual feedback during operations
- **Notifications**: Toast notifications for all actions
- **Mobile Responsive**: Optimized for all screen sizes

## 📁 Web Interface Structure

```
trading-bot/
├── app.py                 # Flask web application
├── templates/
│   └── index.html        # Main web interface
├── static/
│   ├── style.css         # Modern CSS styling
│   └── script.js          # Interactive JavaScript
├── bot.py                # Trading bot (CLI version)
├── bot_demo.py           # Demo trading bot
├── config.py             # Configuration
├── utils.py              # Utilities
└── requirements.txt      # Dependencies
```

## 🛠️ API Endpoints

### Status & Account
- `GET /api/status` - Bot connection status
- `GET /api/account` - Account information
- `GET /api/symbols` - Available trading symbols

### Orders
- `GET /api/orders/open` - Get open orders
- `GET /api/orders/history` - Get order history
- `POST /api/orders/market` - Place market order
- `POST /api/orders/limit` - Place limit order
- `POST /api/orders/cancel` - Cancel order

## 🎯 Usage Examples

### Place a Market Order
1. Select symbol (e.g., BTCUSDT)
2. Choose side (BUY/SELL)
3. Enter quantity
4. Click "Place Market Order"

### Place a Limit Order
1. Select symbol (e.g., ETHUSDT)
2. Choose side (BUY/SELL)
3. Enter quantity and price
4. Click "Place Limit Order"

### Manage Orders
- View all open orders in real-time
- Cancel orders with one click
- Review complete order history
- Track order status changes

## 🔧 Configuration

### Environment Variables
Make sure your `.env` file contains:
```env
BINANCE_API_KEY=your_testnet_api_key_here
BINANCE_API_SECRET=your_testnet_api_secret_here
LOG_LEVEL=INFO
```

### Web Server Settings
The Flask app runs on:
- **Host**: 0.0.0.0 (all interfaces)
- **Port**: 5000
- **Debug**: Enabled (for development)

## 📱 Mobile Support

The web interface is fully responsive and optimized for:
- **Desktop**: Full-featured interface
- **Tablet**: Adapted layout with touch support
- **Mobile**: Compact, touch-friendly design

## 🔒 Security Features

- **Testnet Only**: Designed exclusively for Binance Futures Testnet
- **API Key Protection**: Secure environment variable handling
- **Input Validation**: All inputs are validated server-side
- **Error Handling**: Comprehensive error management
- **CORS Protection**: Secure API endpoints

## 🚨 Important Notes

### Testnet Safety
- **This interface is for Binance Futures Testnet only**
- **Never use real trading API keys**
- **All trades use fake money - no real trading occurs**

### Browser Compatibility
- **Chrome**: Recommended
- **Firefox**: Fully supported
- **Safari**: Fully supported
- **Edge**: Fully supported

## 🐛 Troubleshooting

### Common Issues

1. **"Bot not connected"**
   - Check your API keys in `.env` file
   - Verify you're using testnet keys
   - Restart the web server

2. **"Failed to load symbols"**
   - Check internet connection
   - Verify API key permissions
   - Check server logs

3. **Orders not placing**
   - Verify symbol format (e.g., BTCUSDT)
   - Check quantity and price values
   - Ensure sufficient balance

4. **Web interface not loading**
   - Check if Flask is installed: `pip install flask`
   - Verify port 5000 is available
   - Check firewall settings

### Getting Help

If you encounter issues:
1. Check the browser console for JavaScript errors
2. Check the terminal for Python errors
3. Verify your API keys are correct
4. Ensure you're using testnet environment

## 🔄 Updates

To update the web interface:
1. Download the latest version
2. Update dependencies: `pip install -r requirements.txt --upgrade`
3. Restart the web server: `python app.py`

## 📄 License

This project is for educational purposes. Use at your own risk.

---

**Happy Trading! 🎉**

Your modern web interface is ready! Open http://localhost:5000 to start trading.
