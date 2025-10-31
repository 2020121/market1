import streamlit as st
import requests
import pandas as pd
from datetime import datetime, timedelta

# Your NewsAPI key
API_KEY = 'YOUR_API_KEY'  # Replace with your actual NewsAPI key
BASE_URL = 'https://newsapi.org/v2/everything'

# Function to fetch news based on keywords (small cap stock terms)
def fetch_news(query, from_date, to_date, page_size=20):
    params = {
        'q': query,  # Search term
        'from': from_date,  # Start date
        'to': to_date,  # End date
        'apiKey': API_KEY,
        'pageSize': page_size,
        'language': 'en'  # English language news
    }
    response = requests.get(BASE_URL, params=params)
    return response.json()

# Function to process and format news data
def process_news(news_data):
    if news_data['status'] == 'ok':
        articles = news_data['articles']
        df = pd.DataFrame(articles)
        return df[['source', 'author', 'title', 'description', 'url', 'publishedAt']]
    else:
        return pd.DataFrame()

# Streamlit App
def main():
    # Page configuration
    st.set_page_config(page_title="Small Cap Stock News", layout="wide")

    st.title("Small Cap Stocks News")
    st.markdown("""
    This app provides news related to small cap stocks from the past month. 
    You can filter news by stock symbols or keywords.
    """)

    # Input for stock symbols (can be expanded to more specific symbols)
    small_cap_stocks = st.text_input(
        "Enter small-cap stock keywords or symbols (comma separated)", 
        "Tesla, Microsoft, Apple"
    )
    
    # Calculate date range (last 30 days)
    today = datetime.today()
    last_month = today - timedelta(days=30)
    from_date = last_month.strftime('%Y-%m-%d')
    to_date = today.strftime('%Y-%m-%d')

    # Fetch news
    if small_cap_stocks:
        query = small_cap_stocks
        news_data = fetch_news(query, from_date, to_date)
        news_df = process_news(news_data)

        if not news_df.empty:
            # Display news articles in a table
            st.subheader(f"News for: {small_cap_stocks}")
            st.write(news_df)
        else:
            st.write("No news found for the given query.")
    
    # Footer
    st.markdown("""
    ---
    **Note**: This app uses [NewsAPI](https://newsapi.org/) to fetch news articles.
    """)

if __name__ == "__main__":
    main()
