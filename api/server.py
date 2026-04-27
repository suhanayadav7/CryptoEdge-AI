from fastapi import FastAPI
from agents.data_agent import get_market_data
from agents.prediction_agent import get_prediction
from agents.risk_agent import kelly_formula
from agents.scanner_agent import scan_assets

app = FastAPI(title="CrowdWisdom Trading Bot")


@app.get("/")
def home():
    return {"message": "CrowdWisdom Bot Running"}


@app.get("/predict/{symbol}")
def predict(symbol: str):
    df = get_market_data(symbol.upper())

    price, rsi, signal, confidence = get_prediction(df)

    bet = kelly_formula(confidence / 100)

    return {
        "asset": symbol.upper(),
        "price": price,
        "rsi": rsi,
        "prediction": signal,
        "confidence": confidence,
        "bet_percent": bet
    }


@app.get("/scan")
def scan():
    return scan_assets()
