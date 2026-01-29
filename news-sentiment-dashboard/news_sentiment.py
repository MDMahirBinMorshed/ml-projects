import feedparser
import pandas as pd
from textblob import TextBlob
import matplotlib.pyplot as plt
import seaborn as sns

# 1️⃣ Fetch news headlines from Google News RSS
rss_url = "https://news.google.com/rss/search?q=technology"
feed = feedparser.parse(rss_url)

articles = [entry.title for entry in feed.entries]

# 2️⃣ Create DataFrame
df = pd.DataFrame(articles, columns=["headline"])

# 3️⃣ Sentiment Analysis
def get_sentiment(text):
    polarity = TextBlob(text).sentiment.polarity
    if polarity > 0:
        return "Positive"
    elif polarity < 0:
        return "Negative"
    else:
        return "Neutral"

df["sentiment"] = df["headline"].apply(get_sentiment)

# 4️⃣ Visualization
plt.figure(figsize=(6,4))
sns.countplot(x="sentiment", data=df)
plt.title("News Sentiment Analysis")
plt.show()

# Optional: print dataframe
print(df.head())
