# pip install fastapi uvicorn httpx
# pip install "uvicorn[standard]" (for better performance)
# Run the server with: uvicorn main:app --reload

import httpx


from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles 


app = FastAPI() 

# Load the static files from the "static" directory
app.mount("/static", StaticFiles(directory="static"), name="static")

# List of symbols to track
TRACKED_SYMBOLS = [
    "BTC",
    "ETH",
    "XRP",
    "AVAX",
    "BNB",
    "ADA",
    "SOL",
    "DOT",
    "DOGE",
    "LINK",
    "MATIC",
    "TRX"
]

QUOTE_CURRENCY = "USD"

# Root endpoint to serve the HTML page
@app.get("/", response_class=HTMLResponse)
async def root():
    with open("static/index.html", "r", encoding="utf-8") as f:
        return f.read()

# Endpoint to get cryptocurrency rates
@app.get("/rates")
async def get_cryptorates():

    """
        This function retrieves cryptocurrency rates from exchanges such as Binance, Coinbase, Kraken via API and returns them in a dictionary format with current prices and changes for the last 24 hours.
        It also handles errors if it fails to retrieve data from an exchange and returns a corresponding error message.
        For each exchange, an asynchronous HTTP client httpx is used to retrieve data and its public API.
        *!!! Important: character formats may differ from one exchange to another, so you should check them before using.
    *** Translated with www.DeepL.com/Translator (free version) ***

    """

    resulsts = {}

    async with httpx.AsyncClient() as client:
        # Binance API
        binance_data = {}
        for symbol in TRACKED_SYMBOLS:
            pair = symbol + QUOTE_CURRENCY
            try:
                response = await client.get(
                    f"https://api.binance.com/api/v3/ticker/24hr?symbol="
                )
                price = float(response.json()["price"])
                binance_data[symbol] = price
            except Exception:
                binance_data[symbol] = None

        # Coinbase API
        coinbase_data = {}
        for symbol in TRACKED_SYMBOLS:
            pair = f"{symbol}-{QUOTE_CURRENCY}"
            try:
                response = await client.get(
                    f"https://api.coinbase.com/v2/prices/{pair}/spot"
                )
                price = float(response.json()["data"]["amount"])
                coinbase_data[symbol] = price
            except Exception:
                coinbase_data[symbol] = None

        # Kraken API (there are peculiarities with the character format)
        kraken_data = {}
        kraken_pairs = {
            "BTC": "XBTUSD",
            "ETH": "ETHUSD",
            "XRP": "XRPUSD",
            "AVAX": "AVAXUSD",
            "BNB": "BNBUSD",
            "ADA": "ADAUSD",
            "SOL": "SOLUSD",
            "LINL": "LINKUSD",
            "DOT": "DOTUSD",
            "DOGE": "DOGEUSD",
            "MATIC": "MATICUSD",
            "TRX": "TRXUSD"
        }

        try:
            kraken_response = await client.get("https://api.kraken.com/0/public/Ticker?pair=" + ",".join(kraken_pairs.values()))
            data = kraken_response.json()["result"]
            for symbol, pair in kraken_pairs.items():
                try:
                    price = float(data[pair]["c"][0])
                    kraken_data[symbol] = price
                except Exception:
                    kraken_data[symbol] = None
        except Exception:
            for symbol in TRACKED_SYMBOLS:
                kraken_data[symbol] = None

    # Combine results from all exchanges
    resulsts["binance"] = binance_data
    resulsts["coinbase"] = coinbase_data
    resulsts["kraken"] = kraken_data

    return resulsts
