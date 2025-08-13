from dotenv import load_dotenv
load_dotenv()  ##Loading all environment variables

import streamlit as st
import os
import google.generativeai as genai

genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

##Function to load Gemini model and get responses
model = genai.GenerativeModel("gemini-2.5-pro")
def get_gemini_response(question):
    response = model.generate_content(question)
    return response.text

##SETUP Streamlit-APP

st.set_page_config(page_title="Q&A Demo")

st.header("Gemini Pro Application")

input = st.text_input("Input :",key="input")

submit = st.button("Ask the Question")

##When submit is clicked
if submit:
    response = get_gemini_response(input)
    st.subheader("The response is")
    st.write(response)
