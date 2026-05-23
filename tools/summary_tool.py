import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()

genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

model = genai.GenerativeModel("gemini-2.5-flash")

def generate_summary(df):

    prompt = f"""
    Analyze this business dataset.

    Dataset Shape:
    {df.shape}

    Columns:
    {df.columns.tolist()}

    First 5 Rows:
    {df.head().to_string()}

    Generate:
    1. Dataset overview
    2. Business insights
    3. Trends
    4. Anomalies
    5. Recommendations
    """

    response = model.generate_content(prompt)

    return response.text