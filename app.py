
import streamlit as st

# Import your logic file
from src.generate_valid_questions import qgen

st.title("🤖 Llama Chatbot")

user_input = st.text_input("Ask something:")

if user_input:
    try:
        # Call your function
        response = qgen(user_input)
        st.write(response)
    except Exception as e:
        st.write("Error:", e)

