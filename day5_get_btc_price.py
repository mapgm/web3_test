import requests
import time
from datetime import datetime

def get_binance_price():
    try:
        url = "https://api.binance.com/api/v3/ticker/price?symbol=BTCUSDT"
        response = requests.get(url, timeout=5)
        return float(response.json()["price"])
    except Exception as e:
        return f"错误: {e}"

def get_okx_price():
    try:
        url = "https://www.okx.com/api/v5/market/ticker"
        params = {"instId": "BTC-USDT"}
        response = requests.get(url, params=params, timeout=5)
        return float(response.json()["data"][0]["last"])
    except Exception as e:
        return f"错误: {e}"

def get_coingecko_price():
    try:
        url = "https://api.coingecko.com/api/v3/simple/price"
        params = {"ids": "bitcoin", "vs_currencies": "usd"}
        response = requests.get(url, params=params, timeout=5)
        return float(response.json()["bitcoin"]["usd"])
    except Exception as e:
        return f"错误: {e}"

if __name__ == "__main__":
    while True:
        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        binance = get_binance_price()
        okx = get_okx_price()
        coingecko = get_coingecko_price()

        log_line = f"{now} | Binance: {binance} USDT | OKX: {okx} USDT | CoinGecko: {coingecko} USD"

        # 打印到屏幕
        print(log_line)

        # 保存到文件
        with open("btc_price.txt", "a", encoding="utf-8") as f:
            f.write(log_line + "\n")

        time.sleep(5)  # 每 5 秒更新一次