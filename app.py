import os
import requests 
from flask import Flask, render_template, request
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("API_KEY")
BASE_URL = "https://newsapi.org/v2/top-headlines"

# categories for news type
VALID_CATEGORIES = ["general", "business", "entertainment",
                    "health", "science", "sports", "technology"]

app = Flask(__name__)


def fetch_news(category="general"):
    params = {
        "country": "us",
        "apiKey": API_KEY,
        "pageSize": 20,  # Limit to 20 articles
        "category": category
    }
    try:
        response = requests.get(BASE_URL, params=params)
        response.raise_for_status()
        articles = response.json().get("articles", [])
        return [
            {
                "title": a.get("title"),
                "description": a.get("description"),
                "url": a.get("url"),
                "image": a.get("urlToImage")
            }
            for a in articles
        ]
    except requests.RequestException as e:
        print(f"Error fetching news: {e}")
        return []


@app.route('/')
def index():
    # Renders the homepage with category buttons.
    return render_template("index.html", categories=VALID_CATEGORIES)


@app.route('/news', methods=['POST'])
def show_news():
    # Handles form submission and shows news articles based on category.
    category = request.form.get("category", "general")
    
    if category not in VALID_CATEGORIES:
        return "Invalid category", 400
    
    news_data = fetch_news(category)

    if not news_data:
        return "No news articles found", 400

    return render_template("news.html", articles=news_data, category=category)


if __name__ == "__main__":
    app.run(debug=True)
