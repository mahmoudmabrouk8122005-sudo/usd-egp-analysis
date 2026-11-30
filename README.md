# USD/EGP Exchange Rate Analysis

A Python project that downloads five years of real USD/EGP exchange rate data, analyzes it with pandas, visualizes it with matplotlib, and fits a simple linear trend with scikit-learn.

## Data
Daily closing prices of USD/EGP from Yahoo Finance (30 Nov 2021 to 30 Nov 2026, 1,300 rows), downloaded with the yfinance library.

## Key results
- Start price: 15.69 EGP per USD
- Latest price: 54.55 EGP per USD
- Highest price: 56.23 (27 Oct 2026)
- Lowest price: 15.62 (28 Feb 2022)
- Average price: 38.42
- Total change: +247.6%

![USD/EGP chart](usd_egp_chart.png)

## Method
1. `download_data.py` downloads the data and saves it as `usd_egp.csv`.
2. `analyze.py` computes summary statistics with pandas, plots the daily price with a 30-day moving average, and fits a linear regression to estimate the overall trend (about +0.97 EGP per 30 days).

## Limitations
The linear model only shows the long-run average trend. The exchange rate is driven by policy decisions and economic events (for example currency floats), so this model is not a real price forecast.

## How to run
pip install pandas matplotlib scikit-learn yfinance
python download_data.py
python analyze.py

Built by Mahmoud Mabrouk.
