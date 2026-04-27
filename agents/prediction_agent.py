from ta.momentum import RSIIndicator

def get_prediction(df):
    rsi = RSIIndicator(df["close"]).rsi().iloc[-1]
    price = df["close"].iloc[-1]

    if rsi < 30:
        signal = "UP"
        confidence = 82
    elif rsi > 70:
        signal = "DOWN"
        confidence = 82
    else:
        signal = "SIDEWAYS"
        confidence = 65

    return price, round(rsi, 2), signal, confidence
