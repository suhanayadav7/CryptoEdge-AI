from agents.data_agent import get_market_data
from agents.prediction_agent import get_prediction
from agents.risk_agent import kelly_formula
import csv
import os
from datetime import datetime


def scan_assets():
    coins = ["BTC", "ETH", "SOL", "XRP"]
    results = []

    file_exists = os.path.isfile("logs/scans.csv")

    with open("logs/scans.csv", "a", newline="") as file:
        writer = csv.writer(file)

        if not file_exists:
            writer.writerow([
                "time", "asset", "price", "rsi",
                "prediction", "confidence", "bet_percent"
            ])

        for coin in coins:
            df = get_market_data(coin)

            price, rsi, signal, confidence = get_prediction(df)

            bet = kelly_formula(confidence / 100)

            row = [
                datetime.now(),
                coin,
                price,
                rsi,
                signal,
                confidence,
                bet
            ]

            writer.writerow(row)

            results.append({
                "asset": coin,
                "price": price,
                "rsi": rsi,
                "prediction": signal,
                "confidence": confidence,
                "bet_percent": bet
            })

    return results
