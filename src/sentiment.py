import requests
import nltk
from nltk.sentiment.vader import SentimentIntensityAnalyzer
from src.utils import get_logger

logger = get_logger(__name__)

class NewsSentiment:
    def __init__(self, api_key):
        self.api_key = api_key
        try:
            nltk.data.find('sentiment/vader_lexicon.zip')
        except LookupError:
            nltk.download('vader_lexicon', quiet=True)
        self.sia = SentimentIntensityAnalyzer()

    def get_score(self, asset_name):
        if not self.api_key or "your_key" in self.api_key:
            return 0.0
            
        url = f"https://newsapi.org/v2/everything?q={asset_name}&language=en&sortBy=publishedAt&pageSize=15&apiKey={self.api_key}"
        try:
            response = requests.get(url).json()
            articles = response.get('articles', [])
            if not articles: return 0.0
            scores = [self.sia.polarity_scores(a['title'])['compound'] for a in articles if a['title']]
            avg = sum(scores) / len(scores) if scores else 0.0
            logger.info(f"Sentiment for {asset_name}: {avg:.2f}")
            return avg
        except Exception as e:
            logger.error(f"News API Error: {e}")
            return 0.0
