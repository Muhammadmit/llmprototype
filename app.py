import streamlit as st
from openai import OpenAI
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")

# Initialize OpenAI client
client = OpenAI(api_key=api_key)

# Streamlit page setup
st.set_page_config(page_title="Product Description Generator", page_icon="🪄", layout="centered")
st.title("🪄 AI Product Description Generator")
st.caption("Muhammad Hadi | SmartStickies 2025")
st.write("Enter a product name below and get an instant AI-generated product page!")

# Input box
product_name = st.text_input("Product Name", placeholder="e.g. Smart Solar Backpack")

# Button to generate
if st.button("Generate Description"):
    if not product_name.strip():
        st.warning("Please enter a product name!")
    else:
        with st.spinner("Generating description..."):
            prompt = f"""
            Write a professional, engaging product description for "{product_name}".
            Include:
            - A catchy title
            - 3 bullet-point features
            - A short summary paragraph
            Format it neatly for a product info page.
            """

            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {"role": "system", "content": "You are an expert product copywriter."},
                    {"role": "user", "content": prompt}
                ]
            )

            result = response.choices[0].message.content
            st.success("✅ Description generated successfully!")
            st.markdown(result)
