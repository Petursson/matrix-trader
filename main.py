from src.config import Config
from src.data_loader import fetch_market_data
from src.regime import HMMRegimeDetector
from src.sentiment import NewsSentiment
from src.strategy import MatrixStrategy
from src.utils import get_logger

logger = get_logger("Main")

def main():
    logger.info("Starting Matrix Trader...")
    df = fetch_market_data(Config.TICKERS)
    
    hmm = HMMRegimeDetector()
    hmm.train(df['Gold'])
    
    news_bot = NewsSentiment(Config.NEWS_API_KEY)
    
    strategy = MatrixStrategy(df, Config, news_bot)
    candidates = strategy.run()
    
    if not candidates:
        print("\n>>> DECISION: STAY IN GOLD (No opportunities found)")
    else:
        best = max(candidates, key=lambda x: x[1])
        print(f"\n>>> DECISION: ROTATE INTO **{best[0].upper()}** (Z={best[1]:.2f})")

if __name__ == "__main__":
    main()
