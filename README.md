🚀 CryptoEdge AI

Multi-Agent Crypto Prediction & Risk Intelligence Platform

CryptoEdge AI is a modular backend trading intelligence system built with Python and FastAPI that analyzes live cryptocurrency market data, predicts short-term directional moves, and applies quantitative risk management using the Kelly Criterion.

Designed as an internship assessment project, this system demonstrates how multiple backend agents can collaborate to produce actionable trading signals in real time.

⸻

📌 Project Overview

The goal of CryptoEdge AI is to simulate a lightweight autonomous prediction engine for short-term crypto opportunities.

The platform currently supports:

* Live market price retrieval
* Multi-asset scanning
* Short-term directional prediction (UP / DOWN / SIDEWAYS)
* RSI momentum analysis
* Confidence scoring
* Kelly-based bankroll sizing
* CSV trade log generation
* Modular multi-agent backend architecture

⸻

🧠 Core Architecture

CryptoEdge AI follows an agent-based modular design, where each component performs a dedicated responsibility.

Agents Included

1️⃣ Data Agent

Responsible for fetching live market prices and recent asset data.

Supported Assets:

* BTC
* ETH
* SOL
* XRP

2️⃣ Prediction Agent

Uses market indicators such as:

* RSI (Relative Strength Index)
* Momentum logic
* Price trend bias

Outputs:

* Prediction: UP, DOWN, or SIDEWAYS
* Confidence score (%)

3️⃣ Risk Agent

Implements Kelly Criterion principles to recommend capital allocation.

4️⃣ Scanner Agent

Scans multiple assets simultaneously and returns ranked opportunities.

⸻

⚙️ Tech Stack

* Python
* FastAPI
* Uvicorn
* CCXT
* Pandas
* TA
* Git

⸻

📂 Project Structure

CryptoEdge-AI/

agents/

* data_agent.py
* prediction_agent.py
* risk_agent.py
* scanner_agent.py

api/

* server.py

logs/

* scans.csv

requirements.txt
.gitignore
main.py
README.md

⸻

🚀 Installation & Setup

1. Clone Repository

git clone https://github.com/suhanayadav7/CryptoEdge-AI.git

cd CryptoEdge-AI

2. Create Virtual Environment

python3 -m venv venv

source venv/bin/activate

3. Install Dependencies

pip install -r requirements.txt

4. Run Server

uvicorn api.server:app –reload

Server starts at:

http://127.0.0.1:8000

⸻

📡 API Endpoints

GET /

Returns:

{
“message”: “API Running Successfully”
}

GET /predict/BTC

Returns BTC prediction with price, RSI, confidence, and bet sizing.

GET /predict/ETH

Returns ETH prediction.

GET /scan

Returns multiple asset opportunities.

⸻

📈 Prediction Logic

RSI Based Model:

* Below 30 = UP Bias
* Above 70 = DOWN Bias
* 30–70 = SIDEWAYS

Confidence increases when signals are stronger.

⸻

💰 Risk Management

CryptoEdge AI uses a simplified Kelly-based position sizing model:

Higher confidence = Larger suggested allocation
Lower confidence = Smaller allocation

⸻

📝 Logging System

Every scan stores records into:

logs/scans.csv

Example:

time,asset,price,rsi,prediction,confidence,bet_percent

2026-04-27,BTC,76691,33.2,SIDEWAYS,65,30

⸻

🔥 Why This Project Matters

This project demonstrates practical backend engineering skills:

* API Development
* Real-time Data Integration
* Quantitative Logic
* Multi-Agent Design
* Modular Codebase
* Logging & Monitoring
* Git/GitHub Workflow

⸻

🚀 Future Improvements

* Kronos AI forecasting integration
* Polymarket / Kalshi arbitrage scanner
* Hermes Agent orchestration
* OpenRouter LLM reasoning layer
* Web dashboard UI
* Telegram alerts
* Historical backtesting engine

⸻

👩‍💻 Author

Suhana 

Built as part of an internship technical assessment for CrowdWisdomTrading.

⸻

📬 Contact

GitHub: https://github.com/suhanayadav7

⸻

⭐ Final Note

CryptoEdge AI is an MVP demonstrating how modern AI agents and quantitative logic can power next-generation crypto intelligence systems.
