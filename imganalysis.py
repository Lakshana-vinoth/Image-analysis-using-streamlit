import streamlit as st 
import google.generativeai as genai
from PIL import Image
genai.configure(api_key=" ")
model=genai.GenerativeModel("gemini-2.5-flash")
st.title("Image Q&A WITH GEMINI")
a=st.file_uploader("Upload an image", type=["jpg", "jpeg", "png","webp"])
prompt=st.text_input("Enter your question about the image")
c="""You are a conveyor belt care assistant.

Analyze the uploaded image and provide:
1. Types of conveyor belt
2. Rejection rates
3. Type of material used 
4. Usage 
5. Maintance of conveyor belt
6. Suggestions for improvement

Provide the content in the user perfered language
Give clear and simple explanation.

If the image is not a conveyor belt, reply exactly:
"Sorry, I can only analyze conveyor belt-related images."""
if st.button("Submit"):
        img = Image.open(a)
        response = model.generate_content([img,prompt,c])
        st.write(response.text)
