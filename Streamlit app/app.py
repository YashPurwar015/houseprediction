import streamlit as st
import pickle
import pandas as pd

model = pickle.load(open("../Model/model.pkl", "rb"))

st.set_page_config(
    page_title="House Price Prediction",
    page_icon="🏠",
    layout="wide"
)

st.title("🏠 House Price Prediction")

st.write("Enter the house details below.")

bedrooms = st.number_input("Bedrooms", 1, 10, 3)

bathrooms = st.number_input("Bathrooms", 1, 10, 2)

sqft_living = st.number_input("Living Area (sqft)", 500, 10000, 1500)

floors = st.number_input("Floors", 1, 5, 1)

garage = st.number_input("Garage", 0, 5, 1)

parking = st.number_input("Parking", 0, 10, 2)

grade = st.slider("Grade", 1, 13, 7)

condition = st.slider("Condition", 1, 5, 3)

yr_built = st.number_input(
    "Year Built",
    min_value=1900,
    max_value=2026,
    value=2015
)

yr_renovated = st.number_input(
    "Year Renovated (0 if never renovated)",
    min_value=0,
    max_value=2026,
    value=0
)

if st.button("Predict Price"):

    house_age = 2026 - yr_built

    is_renovated = 0 if yr_renovated == 0 else 1

    bath_per_bedroom = bathrooms / bedrooms if bedrooms != 0 else 0

    total_parking = garage + parking

    data = pd.DataFrame({

        "sqft_living": [sqft_living],
        "bedrooms": [bedrooms],
        "bathrooms": [bathrooms],
        "floors": [floors],
        "garage": [garage],
        "parking": [parking],
        "grade": [grade],
        "condition": [condition],
        "house_age": [house_age],
        "is_renovated": [is_renovated],
        "bath_per_bedroom": [bath_per_bedroom],
        "total_parking": [total_parking]

    })

    prediction = model.predict(data)

    price = round(prediction[0], 2)

    st.success(f"🏠 Predicted House Price: ${price:,.2f}")