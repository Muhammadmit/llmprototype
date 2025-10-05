from openai import OpenAI
from dotenv import load_dotenv
import os

# Load .env file
load_dotenv()

# Get API key from .env
api_key = os.getenv("OPENAI_API_KEY")

# Initialize client
client = OpenAI(api_key=api_key)

# --- Main Function ---
def generate_product_page(product_name):
    prompt = f"""
    Generate a short, professional product description for "{product_name}" 
    as if for an online store. Include features and use a friendly tone.
    """

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "You are an expert product copywriter."},
            {"role": "user", "content": prompt}
        ]
    )

    return response.choices[0].message.content

# --- Run the program ---
if __name__ == "__main__":
    product = input("Enter a product name: ")
    print("\nGenerated Description:\n")
    print(generate_product_page(product))

def generate_product_page(product_name):
    prompt = f"""
    Write a short, professional product description for "{product_name}".
    Include:
    - A catchy headline
    - 3 bullet-point features
    - A short summary paragraph
    Format the response neatly.
    """
