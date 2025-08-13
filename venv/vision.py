from dotenv import load_dotenv
load_dotenv()  ##Loading all environment variables

import streamlit as st
import os
import google.generativeai as genai
from PIL import Image

genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

##Function to load Gemini model and get responses
model = genai.GenerativeModel("gemini-2.0-flash-exp")
def get_gemini_response(input , image):
    if input !="":
        response = model.generate_content([input,image])
    else:
        response = model.generate_content(image)
    return response.text

##SETUP Streamlit-APP

st.set_page_config(page_title="GEMINI Image Demo")

st.header("Gemini Flash image Application")

input = st.text_input("Input Promt:",key="input")

upload_file = st.file_uploader("Choose an image..." , type=["jpg","jpeg","png"])
image=""
if upload_file is not None:
    image = Image.open(upload_file)
    st.image(image , caption="Uploaded image.", use_column_width = True)


submit = st.button("Tell me about the image")

##When submit is clicked
if submit:
    response = get_gemini_response(input , image)
    st.subheader("The Response is")
    st.write(response)
