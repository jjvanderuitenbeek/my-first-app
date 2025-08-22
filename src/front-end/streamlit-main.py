import streamlit as st
import requests

st.title("🔢 Simple Streamlit + FastAPI App")

number = st.number_input("Enter a number:", value=2, step=1)

if st.button("Compute Square"):
    try:
        response = requests.get(f"http://127.0.0.1:8000/square/{number}")
        if response.status_code == 200:
            data = response.json()
            st.success(f"The square of {data['number']} is {data['square']}")
        else:
            st.error("Something went wrong with the backend.")
    except Exception as e:
        st.error(f"Error: {e}")
