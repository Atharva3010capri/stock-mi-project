# Stock Price Prediction & Market Trend Analysis

College-level ML project that predicts **next-day stock returns** from engineered
technical indicators, and reconstructs a price prediction from them.

## What's inside

- 24 stationary features (returns, RSI, MACD, Bollinger, volatility, lag returns…)
- 3 models: LinearRegression, RandomForest, HistGradientBoosting
- Comparison against a naive baseline ("tomorrow = today")
- Chronological train/test split (no data leakage)
- Next-day forecast using a model refit on 100% of valid data

## Setup (Windows)

1. Install Python 3.10+ from https://www.python.org/downloads/
   (tick **"Add Python to PATH"** during install).
2. Double-click **`run.bat`**.
   That's it — it creates a virtual environment, installs requirements,
   and runs the project.

Alternatively, from PowerShell:

    python -m venv .venv
    .venv\Scripts\activate
    pip install -r requirements.txt
    python main.py

## Output

- Console: model comparison table + next-day forecast
- `outputs/plots/predictions.png` — Actual vs Predicted prices
- `outputs/plots/returns_scatter.png` — predicted vs actual returns
- `outputs/plots/feature_importance.png` — what the model relies on
- `outputs/models/best_model.joblib` — saved production model

## Configuration

Edit `config.py` to change the ticker (`AAPL`, `MSFT`, `TSLA`, `RELIANCE.NS`, …),
date range, or test size.

## Why predict returns, not prices?

Predicting price directly yields R² ≈ 0.99 because tomorrow ≈ today — a useless
model. Predicting returns forces the model to learn actual signal, and lets us
report **directional accuracy**, the only metric that matters for trading.

## Honest limitations

- Stock returns are extremely noisy — expect directional accuracy close to 50%.
- Results are not reproducible for future dates (markets are non-stationary).
- This project is for **education**, not financial advice.