# 😊 Emotion Detection Web App

An end-to-end NLP-based web application that predicts human emotions from text input using machine learning models. Built with classical NLP techniques and deployed via an interactive Streamlit interface for real-time predictions.

---

## 🚀 Features

- 🧠 Emotion classification from user input text  
- ⚡ Real-time prediction via web interface  
- 🔍 Comparison of multiple ML models and text representations  
- 📊 Performance evaluation across different approaches  
- 🖥️ Interactive UI built using Streamlit  

---

## 🧠 Tech Stack

- Python  
- Scikit-learn  
- Pandas, NumPy  
- NLP Techniques: Bag of Words (BoW), TF-IDF, N-grams  
- Streamlit (Web App)

---

## 📊 Problem Statement

Accurately detecting human emotions from textual data is essential for building intelligent systems such as chatbots, recommendation engines, and sentiment analysis tools.

This project focuses on developing an end-to-end machine learning pipeline for emotion classification, comparing multiple text representation techniques (BoW, TF-IDF, n-grams) and models to understand their impact on capturing contextual nuances and improving prediction accuracy

---

## ⚙️ Approach

### 1. Text Preprocessing
- Lowercasing  
- Stopword removal  
- Tokenization  

---

### 2. Feature Engineering

- **Bag of Words (BoW)** → Captures word frequency  
- **TF-IDF** → Weighs importance of words  
- **N-grams** → Captures phrase-level context and negation  

---

### 3. Model Training

- Logistic Regression  
- Multinomial Naive Bayes  

Models were trained and evaluated on different feature representations to compare performance.

---

## 📈 Results

| Model                  | Representation | Accuracy |
|----------------------|--------------|----------|
| Logistic Regression  | Bag of Words | **88.87%** |
| Logistic Regression  | TF-IDF       | 84.25%   |

---

## 🧪 Key Insights

- Bag-of-Words outperformed TF-IDF in this dataset  
- N-grams significantly improved handling of negation (e.g., "not happy")  
- Logistic Regression performed better than MultinomialNB overall  

---

## 🖥️ Web Application

Built an interactive UI using Streamlit:

- Users can input custom text  
- Model predicts emotion in real-time  
- Simple and intuitive interface  

---

## ⚙️ Setup & Installation

```bash
git clone https://github.com/Tiyas17/Emotion-Detection-web-app.git
cd emotion-detection
pip install -r requirements.txt
streamlit run app.py
