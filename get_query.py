API_KEY = 'AIzaSyBGZrD_xrtoPav2DHivNCDDvpfepmSQkPY'

# utils/query_generator.py

import os
import requests
import time
# from dotenv import load_dotenv

# load_dotenv()
# API_KEY = os.getenv("GEMINI_API_KEY")
time.sleep(2) 
ENDPOINT = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-pro:generateContent?key={API_KEY}"

def generate_pandas_code_gemini(question, schema):
    schema_str = "\n".join([f"- {col['name']}: {col['dtype']}" for col in schema])

    prompt = f"""
You are a Python assistant. A CSV file has been loaded into a pandas DataFrame called `df`.

Schema:
{schema_str}

Write pandas code to answer this question:
"{question}"

Only return valid Python code starting with `df`, and nothing else.
"""

    payload = {
        "contents": [{
            "parts": [{"text": prompt}]
        }]
    }

    headers = {"Content-Type": "application/json"}

    response = requests.post(ENDPOINT, headers=headers, json=payload)
    response.raise_for_status()

    result = response.json()
    return result['candidates'][0]['content']['parts'][0]['text'].strip()

if __name__ == "__main__":
    schema = [
        {"name": "country", "dtype": "object"},
        {"name": "sales", "dtype": "float64"}
    ]
    question = "What are the total sales in each country?"
    code = generate_pandas_code_gemini(question, schema)
    print("Generated Code:\n", code)
