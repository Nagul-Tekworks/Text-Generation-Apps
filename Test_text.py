import streamlit as st
from google import genai
from dotenv import load_dotenv
import os

# Load environmental variables
load_dotenv()

# Read API Key
api_key=os.getenv("GEMINI_API_KEY")

# Initialize gemini client
client=genai.Client(api_key=api_key)

# Streamlit app
st.title("Text Generation app")
st.write("Generate Text using gemini API")

#get user prompt
promt=st.text_area("Enter your prompt here :",placeholder="what is Java")

if st.button("Generate"):
    with st.spinner("Generating response....."):
        response=client.models.generate_content(model="gemini-2.5-flash",contents=promt)
        st.write(response.text)

