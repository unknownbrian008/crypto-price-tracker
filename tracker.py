import requests
import time
from config import CRYPTO_ID, CURRENCY, INTERVAL

last_price = None


def get_price():
    url = f"https://api.coingecko.com/api/v3/simple/price?ids={CRYPTO_ID}&vs_currencies={CURRENCY}"
    response = requests.get(url)
    data = response.json()
    return data[CRYPTO_ID][CURRENCY]


def track_price():
    global last_price
    print(f"Tracking {CRYPTO_ID.upper()} price in {CURRENCY.upper()}...\n")

    while True:
        try:
            price = get_price()

            if last_price is None:
                print(f"Current Price: ${price}")
            else:
                change = price - last_price
                percent = (change / last_price) * 100

                if change > 0:
                    symbol = "📈"
                elif change < 0:
                    symbol = "📉"
                else:
                    symbol = "➖"

                print(f"{symbol} Price: ${price} | Change: {change:.2f} ({percent:.2f}%)")

            last_price = price
            time.sleep(INTERVAL)

        except Exception as e:
            print("Error:", e)
            time.sleep(INTERVAL)


if __name__ == "__main__":
    track_price()
