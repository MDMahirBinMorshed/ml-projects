# Fake News Classification using NLP

## Overview
This project implements a machine learning pipeline to classify news articles
as **Fake** or **Real** using Natural Language Processing (NLP) techniques.

## Dataset
- Source: Kaggle — Fake and Real News Dataset
- The dataset consists of two files:
  - Fake news articles
  - Real news articles
- A binary label was assigned:
  - 0 = Fake
  - 1 = Real

## Methodology
1. Data loading and merging
2. Text cleaning and preprocessing
3. TF-IDF feature extraction
4. Logistic Regression model training
5. Model evaluation using accuracy and confusion matrix

## Results
- Accuracy: **~98%**
- The model demonstrates strong performance in distinguishing fake and real news.

## Technologies Used
- Python
- Pandas
- scikit-learn
- Matplotlib
- Jupyter Notebook

## Future Improvements
- Experiment with deep learning models (LSTM, BERT)
- Hyperparameter tuning
- Deploy the model as a REST API
