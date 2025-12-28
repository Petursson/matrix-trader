import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    NEWS_API_KEY = os.getenv("NEWS_API_KEY")
    
    TICKERS = {
        'Gold': 'GC=F', 
        'Silver': 'SI=F', 
        'Platinum': 'PL=F',
        'Oil': 'CL=F', 
        'Copper': 'HG=F', 
        'Stocks': 'SPY', 
        'Bitcoin': 'BTC-USD'
    }
    
    LOOKBACK_YEARS = 5
    Z_SCORE_THRESHOLD = 1.5
    SMA_MONTHS = 10
