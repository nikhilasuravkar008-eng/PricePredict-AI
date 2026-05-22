import streamlit as st
import pickle
import pandas as pd

model = pickle.load(open("models/trained_model.pkl", "rb"))

st.title("PricePredict AI")

area = st.number_input("Area", value=1000)
bedrooms = st.number_input("Bedrooms", value=2)
bathrooms = st.number_input("Bathrooms", value=1)
stories = st.number_input("Stories", value=1)
parking = st.number_input("Parking", value=1)

input_data = pd.DataFrame({
    'area': [area],
    'bedrooms': [bedrooms],
    'bathrooms': [bathrooms],
    'stories': [stories],
    'parking': [parking],

    'mainroad_yes': [1],
    'guestroom_yes': [0],
    'basement_yes': [0],
    'hotwaterheating_yes': [0],
    'airconditioning_yes': [1],
    'prefarea_yes': [0],
    'furnishingstatus_semi-furnished': [1],
    'furnishingstatus_unfurnished': [0]
})

# Predict
if st.button("Predict Amount"):
    
    prediction = model.predict(input_data)

    st.success(f"Predicted Amount : ₹ {prediction[0]:,.2f}")
#     git init
# git add README.md
# git commit -m "first commit"
# git branch -M main
# git remote add origin https://github.com/nikhilasuravkar008-eng/PricePredict-AI.git
# git push -u origin main
# git branch -M main
# git remote add origin YOUR_GITHUB_REPO_LINK
# git push -u origin main