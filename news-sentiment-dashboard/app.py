import streamlit as st
import feedparser
import pandas as pd
from textblob import TextBlob
import time


st.set_page_config(page_title="News Sentiment Dashboard", layout="centered")
st.title("📰 News Sentiment Dashboard")
st.write("Sentiment analysis of latest technology news headlines.")


rss_feeds = [
    "https://news.google.com/rss/search?q=technology",  # primary
    "https://rss.nytimes.com/services/xml/rss/nyt/Technology.xml"  # backup
]


def fetch_feed(url, retries=3, delay=1):
    """Fetch RSS feed with retries if empty"""
    for i in range(retries):
        feed = feedparser.parse(url, request_headers={'User-Agent': 'Mozilla/5.0'})
        if feed.entries:
            return feed
        else:
            time.sleep(delay)
    return feed  



feed = None
for url in rss_feeds:
    feed = fetch_feed(url)
    if feed.entries:
        st.info(f"Fetched articles from: {url}")
        break


articles = [entry.title for entry in feed.entries]

if not articles:
    st.warning("No articles found from any feed. Please try again later.")
else:

    df = pd.DataFrame(articles, columns=["headline"])


    def get_sentiment(text):
        polarity = TextBlob(text).sentiment.polarity
        if polarity > 0:
            return "Positive"
        elif polarity < 0:
            return "Negative"
        else:
            return "Neutral"

    df["sentiment"] = df["headline"].apply(get_sentiment)

    st.subheader("Sentiment Counts")
    st.bar_chart(df["sentiment"].value_counts())


    st.subheader("Headlines & Sentiment")
    st.dataframe(df)
