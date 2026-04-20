import streamlit as st
import pickle

# Load model & vectorizer
model = pickle.load(open("model.pkl", "rb"))
vectorizer = pickle.load(open("vectorizer.pkl", "rb"))

st.title("🧠 Emotion Detection App")

user_input = st.text_area("Enter your text:")

if st.button("Predict"):
    if user_input.strip() != "":
        vec = vectorizer.transform([user_input])
        pred = model.predict(vec)[0]
        st.success(f"Emotion: {pred}")
    else:
        st.warning("Please enter text")