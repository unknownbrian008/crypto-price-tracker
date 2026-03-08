# Crypto Price Tracker

A simple Python script that tracks cryptocurrency price fluctuations in real time using the CoinGecko API.

## Features

- Real-time crypto price tracking
- Shows price increase or decrease
- Simple terminal output
- Configurable cryptocurrency and update interval

## Installation

Clone the repository:

git clone https://github.com/unknownbrian008/crypto-price-tracker.git

Navigate to the folder:

cd crypto-price-tracker

Install dependencies:

pip install -r requirements.txt

## Usage

Run the tracker:

python tracker.py

## Configuration

Edit config.py to change:

CRYPTO_ID = "bitcoin"
CURRENCY = "usd"
INTERVAL = 5

## Example Output

Tracking BITCOIN price in USD...

📈 Price: $63280 | Change: 30.00 (0.05%)

## API Source

CoinGecko Public API
