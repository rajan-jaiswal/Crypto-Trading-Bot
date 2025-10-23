# 🚀 Binance Futures Testnet Trading Bot

A complete Python trading bot for Binance Futures Testnet with a beautiful command-line interface.

## 📋 Features

- **Market Orders**: Place instant buy/sell orders at current market price
- **Limit Orders**: Place orders at specific price levels
- **Stop-Limit Orders**: Advanced order types with stop prices
- **Account Management**: View account balance and information
- **Order Management**: View open orders, order history, and cancel orders
- **Symbol Information**: Get detailed information about trading pairs
- **Robust Error Handling**: Comprehensive error handling and logging
- **Beautiful CLI**: Rich, colorful command-line interface
- **Input Validation**: All inputs are validated before processing

## 🛠️ Installation

### Prerequisites

- Python 3.7 or higher
- Binance Futures Testnet account
- Testnet API keys

### Setup

1. **Clone or download this project**
   ```bash
   # If you have git installed
   git clone <repository-url>
   cd trading-bot
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Get Binance Futures Testnet API Keys**
   - Go to [Binance Futures Testnet](https://testnet.binancefuture.com/)
   - Create an account or log in
   - Go to API Management
   - Create new API keys
   - **Important**: Use only testnet keys, never real trading keys!

4. **Configure environment variables**
   - Copy `env_template.txt` to `.env`
   - Edit `.env` file with your testnet API keys:
   ```env
   BINANCE_API_KEY=your_testnet_api_key_here
   BINANCE_API_SECRET=your_testnet_api_secret_here
   LOG_LEVEL=INFO
   ```

## 🚀 Usage

### Running the Bot

```bash
python bot.py
```

### Main Menu Options

1. **Place Market Order** - Execute orders immediately at current market price
2. **Place Limit Order** - Place orders at specific price levels
3. **Place Stop-Limit Order** - Advanced orders with stop prices
4. **View Account Info** - Check your testnet account balance
5. **View Open Orders** - See all active orders
6. **View Order History** - Review past orders
7. **Cancel Order** - Cancel specific orders
8. **Get Symbol Info** - Get detailed information about trading pairs

### Example Usage

1. **Market Order Example**:
   - Symbol: `BTCUSDT`
   - Side: `BUY`
   - Quantity: `0.001`

2. **Limit Order Example**:
   - Symbol: `ETHUSDT`
   - Side: `SELL`
   - Quantity: `0.1`
   - Price: `2000.00`

## 📁 Project Structure

```
trading-bot/
├── bot.py              # Main trading bot and CLI interface
├── config.py           # Configuration and environment variables
├── utils.py            # Helper functions and utilities
├── requirements.txt    # Python dependencies
├── env_template.txt    # Environment variables template
├── README.md          # This file
└── logs/              # Log files directory
    └── trading_bot.log # Bot activity logs
```

## 🔧 Configuration

### Environment Variables

- `BINANCE_API_KEY`: Your Binance Futures Testnet API key
- `BINANCE_API_SECRET`: Your Binance Futures Testnet API secret
- `LOG_LEVEL`: Logging level (DEBUG, INFO, WARNING, ERROR, CRITICAL)

### Logging

All bot activities are logged to `logs/trading_bot.log` and displayed in the console. Log levels can be configured via the `LOG_LEVEL` environment variable.

## ⚠️ Important Notes

### Testnet Only
- **This bot is designed for Binance Futures Testnet only**
- **Never use real trading API keys with this bot**
- **Testnet uses fake money - no real trading occurs**

### API Key Security
- Keep your API keys secure
- Never share your API keys
- Use only testnet keys for testing
- Consider using IP restrictions on your API keys

### Risk Disclaimer
- This is educational software for testing purposes
- Always test thoroughly before using with real funds
- Trading involves risk - never invest more than you can afford to lose
- The authors are not responsible for any financial losses

## 🐛 Troubleshooting

### Common Issues

1. **"API keys not found"**
   - Make sure you have created a `.env` file
   - Check that your API keys are correctly set in the `.env` file

2. **"Connection Error"**
   - Verify your API keys are correct
   - Check your internet connection
   - Ensure you're using testnet API keys, not mainnet

3. **"Invalid symbol"**
   - Use uppercase symbols (e.g., `BTCUSDT`, not `btcusdt`)
   - Check that the symbol exists on Binance Futures

4. **"Invalid quantity"**
   - Ensure quantity is a positive number
   - Check minimum quantity requirements for the symbol

### Getting Help

If you encounter issues:
1. Check the logs in `logs/trading_bot.log`
2. Verify your API keys are correct
3. Ensure you're using the testnet environment
4. Check that all dependencies are installed

## 📚 Dependencies

- `python-binance`: Binance API client
- `python-dotenv`: Environment variable management
- `requests`: HTTP requests
- `rich`: Beautiful terminal output
- `colorama`: Cross-platform colored terminal text

## 🔄 Updates

To update the bot:
1. Download the latest version
2. Update dependencies: `pip install -r requirements.txt --upgrade`
3. Restart the bot

## 📄 License

This project is for educational purposes. Use at your own risk.

---

**Happy Trading! 🎉**

Remember: This is a testnet bot - no real money is involved!
