# Binance Futures Trading Bot

Python CLI trading bot for Binance Futures Testnet.

## Setup

1 Install dependencies
pip install -r requirements.txt

2 Add API keys in cli.py

3 Run bot

MARKET order
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.01

LIMIT order
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.01 --price 60000

## Features

- Market and Limit orders
- BUY and SELL supported
- CLI input
- Logging to bot.log
- Error handling