import sys
import requests
import yfinance as yf
import json
from datetime import datetime

# Inputs: python github_stock_sync.py <repo_name> <ticker>
REPO_NAME = sys.argv[1] 
TICKER = sys.argv[2]

def fetch_correlation_data(repo, ticker):
    try:
        # 1. Fetch GitHub Developer Momentum
        gh_url = f"https://api.github.com/repos/{repo}"
        gh_response = requests.get(gh_url).json()
        stars = gh_response.get("stargazers_count", 0)
        forks = gh_response.get("forks_count", 0)

        # 2. Fetch US Stock Data
        stock = yf.Ticker(ticker)
        current_price = stock.fast_info['last_price']
        
        # 3. Output for the Agent
        output = {
            "timestamp": datetime.now().strftime("%Y-%m-%d"),
            "repository": repo,
            "github_stars": stars,
            "github_forks": forks,
            "stock_ticker": ticker.upper(),
            "stock_price_usd": round(current_price, 2),
        }
        print(json.dumps(output))

    except Exception as e:
        print(json.dumps({"error": str(e)}))

if __name__ == "__main__":
    fetch_correlation_data(REPO_NAME, TICKER)