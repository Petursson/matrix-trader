import yfinance as yf
import pandas as pd
from src.utils import get_logger

logger = get_logger(__name__)

def fetch_market_data(tickers, period="5y"):
    logger.info(f"Fetching data for {len(tickers)} assets...")
    try:
        df = yf.download(list(tickers.values()), period=period, interval="1d", progress=False)['Adj Close']
        inv_map = {v: k for k, v in tickers.items()}
        df.rename(columns=inv_map, inplace=True)
        df.dropna(inplace=True)
        logger.info(f"Data successfully loaded: {len(df)} rows.")
        return df
    except Exception as e:
        logger.error(f"Failed to fetch market data: {e}")
        raise
