import pandas as pd
from src.utils import get_logger

logger = get_logger(__name__)

class MatrixStrategy:
    def __init__(self, data, config, sentiment_engine):
        self.df = data
        self.cfg = config
        self.sentiment = sentiment_engine

    def run(self):
        candidates = []
        logger.info("Running Strategy Analysis...")
        lookback_z = 252 * self.cfg.LOOKBACK_YEARS
        assets = [k for k in self.cfg.TICKERS.keys() if k != 'Gold']
        
        print("\n" + "="*80)
        print(f"{'ASSET':<10} | {'VALUATION (Z)':<15} | {'TREND':<10} | {'SENTIMENT':<10} | {'VERDICT'}")
        print("-" * 80)

        for asset in assets:
            ratio = self.df['Gold'] / self.df[asset]
            z_score = (ratio.iloc[-1] - ratio.rolling(lookback_z).mean().iloc[-1]) / ratio.rolling(lookback_z).std().iloc[-1]
            
            sma = self.df[asset].rolling(200).mean().iloc[-1]
            price = self.df[asset].iloc[-1]
            is_uptrend = price > sma
            
            score = self.sentiment.get_score(asset)
            
            status = "WAIT"
            if z_score > self.cfg.Z_SCORE_THRESHOLD:
                if is_uptrend:
                    if score > -0.2:
                        status = "✅ BUY"
                        candidates.append((asset, z_score))
                    else:
                        status = "❌ NEWS VETO"
                else:
                    status = "⚠️ TRAP"
            elif z_score < -self.cfg.Z_SCORE_THRESHOLD:
                status = "SELL"
            
            trend_str = "UP" if is_uptrend else "DOWN"
            sent_str = "Positive" if score > 0.1 else "Negative" if score < -0.1 else "Neutral"
            print(f"{asset:<10} | {z_score:>6.2f}          | {trend_str:<10} | {sent_str:<10} | {status}")

        print("-" * 80)
        return candidates
