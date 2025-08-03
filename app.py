import streamlit as st
import pandas as pd
import pickle
import base64

image_path='/Car Price/pngtree-car-rental-car-advertisement-picture-image_1015881.jpg'
def get_base64(image_path):
    with open(image_path, "rb") as f:
        data = f.read()
    return base64.b64encode(data).decode()

def get_base64(file):
    with open(file, "rb") as f:
        data = f.read()
    return base64.b64encode(data).decode()

def set_background(image_file):
    img_base64 = get_base64(image_file)
    st.markdown(
        f"""
        <style>
        .stApp {{
            background-image: url("data:image/jpg;base64,{img_base64}");
            background-size: cover;
            background-position: center;
            background-repeat: no-repeat;
            background-attachment: fixed;
        }}
        </style>
        """,
        unsafe_allow_html=True
    )

set_background("background.jpg")  


model = pickle.load(open('LinearRegressionModel.pkl', 'rb'))


st.title("Car Price Prediction")

car = pd.read_csv("Cleaned_Car_data.csv")


company = st.selectbox("Select Company", sorted(car['company'].unique()))
car_models = car[car['company'] == company]['name'].unique()
car_model = st.selectbox("Select Car Model", sorted(car_models))

years = car[(car['company'] == company) & (car['name'] == car_model)]['year'].unique()
year = st.selectbox("Select Year", sorted(years, reverse=True))

fuel_type = st.selectbox("Select Fuel Type", sorted(car['fuel_type'].unique()))

kms_driven = st.number_input("Enter KMs Driven", min_value=0, value=10000, step=100)

if st.button("Predict Price"):
    input_df = pd.DataFrame([[car_model, company, year, fuel_type, kms_driven]],
                            columns=['name', 'company', 'year', 'fuel_type', 'kms_driven'])
    prediction = model.predict(input_df)[0]

    st.markdown(f"""
        <div style='background-color: #e6f2ff; padding: 12px; border-left: 6px solid #3399ff; border-radius: 6px;'>
            <span style='font-size: 18px;'>Estimated Price: </span>
            <span style='font-size: 20px; color: #003366; font-weight: bold;'>{round(prediction, 2)}</span>
        </div>
    """, unsafe_allow_html=True)
