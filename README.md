# Gap Fill Trading Bot

A Python-based automated intraday trading bot designed to test gap-fill trading strategies in the Indian stock market using the Dhan API.

## Project Goal

The goal is to identify stocks with significant opening gaps among Nifty 50 stocks and test whether their prices return to the previous trading day's closing price.

This project focuses on experimenting with automated trading, collecting market data, and analysing strategy performance.

## Trading Strategy

The initial strategy follows these rules:

- Monitor all 50 Nifty 50 stocks.
- Calculate the opening gap percentage for each stock.
- Identify the stock with the largest absolute gap.
- Gap-up → SELL (intraday short).
- Gap-down → BUY.
- Target: Previous trading day's closing price.
- Initial position size: ₹2,000.
- Maximum one trade per day.

Stop-loss and other execution rules will be researched and implemented before live trading.

## Technology Stack

- Python
- DhanHQ API
- Pandas
- PostgreSQL (planned)

## Project Status

**Currently in development.**

Planned milestones:

- [x] Initial project setup
- [ ] Dhan API authentication
- [ ] Live market data integration
- [ ] Nifty 50 stock monitoring
- [ ] Opening gap calculation and ranking
- [ ] Gap-fill trading logic
- [ ] Order management
- [ ] Trade history and performance analysis
- [ ] Paper trading and live testing

## Disclaimer

This project is for educational and experimental purposes.

Automated trading involves financial risk. The strategy is not guaranteed to be profitable. Test thoroughly before using real money.