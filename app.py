import streamlit as st
import pickle
import numpy as np

# Load model and scaler
model = pickle.load(open("model.pkl", "rb"))
scaler = pickle.load(open("scaler.pkl", "rb"))

# Title
st.title("❤️ Heart Disease Prediction System")
st.write("Enter the patient's details below to predict the 10-year risk of heart disease.")

# User Inputs
male = st.selectbox("Gender", ["Female", "Male"])
male = 1 if male == "Male" else 0

age = st.number_input("Age", min_value=20, max_value=100, value=40)

education = st.selectbox("Education Level", [1, 2, 3, 4])

currentSmoker = st.selectbox("Current Smoker", ["No", "Yes"])
currentSmoker = 1 if currentSmoker == "Yes" else 0

cigsPerDay = st.number_input("Cigarettes Per Day", min_value=0, max_value=100, value=0)

BPMeds = st.selectbox("BP Medication", ["No", "Yes"])
BPMeds = 1 if BPMeds == "Yes" else 0

prevalentStroke = st.selectbox("Previous Stroke", ["No", "Yes"])
prevalentStroke = 1 if prevalentStroke == "Yes" else 0

prevalentHyp = st.selectbox("Hypertension", ["No", "Yes"])
prevalentHyp = 1 if prevalentHyp == "Yes" else 0

diabetes = st.selectbox("Diabetes", ["No", "Yes"])
diabetes = 1 if diabetes == "Yes" else 0

totChol = st.number_input("Total Cholesterol", min_value=100, max_value=700, value=200)

sysBP = st.number_input("Systolic Blood Pressure", min_value=80, max_value=300, value=120)

diaBP = st.number_input("Diastolic Blood Pressure", min_value=40, max_value=200, value=80)

BMI = st.number_input("BMI", min_value=10.0, max_value=60.0, value=25.0)

heartRate = st.number_input("Heart Rate", min_value=30, max_value=200, value=70)

glucose = st.number_input("Glucose", min_value=40, max_value=500, value=80)

# Prediction Button
if st.button("Predict"):

    input_data = np.array([[male, age, education, currentSmoker, cigsPerDay,
                            BPMeds, prevalentStroke, prevalentHyp, diabetes,
                            totChol, sysBP, diaBP, BMI, heartRate, glucose]])

    input_data = scaler.transform(input_data)

    prediction = model.predict(input_data)

    if prediction[0] == 1:
        st.error("⚠️ High Risk of Heart Disease")
    else:
        st.success("✅ Low Risk of Heart Disease")
        