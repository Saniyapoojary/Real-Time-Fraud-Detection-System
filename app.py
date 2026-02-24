import streamlit as st
import pandas as pd
import joblib
import json
import time

st.title("Real-Time Fraud Detection System (Simulated Kafka)")

model = joblib.load("fraud_model.pkl")

if st.button("Start Monitoring"):

    while True:
        try:
            with open("stream.json", "r") as f:
                transaction = json.load(f)

            amount = transaction["amount"]

            input_data = [0]*30
            input_data[-1] = amount

            input_df = pd.DataFrame([input_data], columns=model.feature_names_in_)

            prediction = model.predict(input_df)

            st.write("Transaction Amount:", amount)

            if prediction[0] == 1:
                st.error("⚠ Fraud Detected!")
            else:
                st.success("✅ Legitimate Transaction")

            time.sleep(3)

        except:
            st.write("Waiting for transactions...")
            time.sleep(2)