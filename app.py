import streamlit as st
import numpy as np
import pickle

model = pickle.load(open("model.pkl", "rb"))

st.set_page_config(page_title="Seed Classification", layout="centered")
st.title("🌱 Seed Classification App")

Area = st.number_input("Area", value=0.0)
Perimeter = st.number_input("Perimeter", value=0.0)
Major_Axis_Length = st.number_input("Major Axis Length", value=0.0)
Minor_Axis_Length = st.number_input("Minor Axis Length", value=0.0)
Convex_Area = st.number_input("Convex Area", value=0.0)
Equiv_Diameter = st.number_input("Equivalent Diameter", value=0.0)
Eccentricity = st.number_input("Eccentricity", value=0.0)
Solidity = st.number_input("Solidity", value=0.0)
Extent = st.number_input("Extent", value=0.0)
Roundness = st.number_input("Roundness", value=0.0)
Aspect_Ration = st.number_input("Aspect Ratio", value=0.0)
Compactness = st.number_input("Compactness", value=0.0)

if st.button("Predict"):
    input_data = np.array([[
        Area,
        Perimeter,
        Major_Axis_Length,
        Minor_Axis_Length,
        Convex_Area,
        Equiv_Diameter,
        Eccentricity,
        Solidity,
        Extent,
        Roundness,
        Aspect_Ration,
        Compactness
    ]], dtype=float)   # 👈 force numeric

    prediction = model.predict(input_data)

    st.success(f"✅ Predicted Class: {prediction[0]}")
