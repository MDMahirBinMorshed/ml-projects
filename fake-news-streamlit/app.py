import streamlit as st
import pickle
from sklearn.pipeline import Pipeline

with open("tfidf_vectorizer.pkl", "rb") as f:
    tfidf = pickle.load(f)

with open("logistic_model.pkl", "rb") as f:
    model = pickle.load(f)

pipeline = Pipeline([
    ("tfidf", tfidf),
    ("model", model)
])

# Streamlit UI
st.set_page_config(page_title="Fake News Detector", layout="centered")
st.title("📰 Fake News Detection App")
st.write("Enter a news article below to check whether it is **Fake** or **Real**.")

user_input = st.text_area("News Article Text", height=200)

if st.button("Predict"):
    if user_input.strip() == "":
        st.warning("Please enter some text.")
    else:
        # Use the pipeline to handle both vectorization and prediction
        prediction = pipeline.predict([user_input])[0]
        result = "REAL 🟢" if prediction == 1 else "FAKE 🔴"
        st.subheader(f"Prediction: {result}")
