import ccxt
import pandas as pd

def get_market_data(symbol):
    exchange = ccxt.binance()
    pair = f"{symbol}/USDT"

    ohlcv = exchange.fetch_ohlcv(pair, timeframe='5m', limit=100)

    df = pd.DataFrame(ohlcv, columns=[
        'time', 'open', 'high', 'low', 'close', 'volume'
    ])

    return df
