OPENROUTER_API_KEY = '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'
# utils/query_generator.py

import os
import requests
# from dotenv import load_dotenv

# load_dotenv()
# OPENROUTER_API_KEY = os.getenv("API_KEY")
# MODEL = "mistral:instruct"  # You can change this to another one like "gemma:7b-it"
MODEL = "mistralai/mistral-7b-instruct:free"

def get_pandas_code(question, schema):
    schema_str = "\n".join([f"- {col['name']}: {col['dtype']}" for col in schema])

    prompt = f"""
    You are a very serious pandas expert.
    A user uploaded a CSV file, and it is loaded into a pandas DataFrame called `df`.
    Answer the only question do not add any text.
    Schema:
    {schema_str}

    Question: "{question}"

    Write pandas code in a way that the user sees clear answer.
    Only return valid Python code starting with `df`, and very strictly nothing else.
    """

    url = "https://openrouter.ai/api/v1/chat/completions"
    
    headers = {
        "Authorization": f"Bearer {OPENROUTER_API_KEY}",
        "Content-Type": "application/json"
    }

    data = {
        "model": MODEL,
        "messages": [{"role": "user", "content": prompt}],
        "temperature": 0.3
    }

    response = requests.post(url, headers=headers, json=data)
    response.raise_for_status()

    return response.json()["choices"][0]["message"]["content"].strip()
if __name__ == "__main__":
    schema = [
        {"name": "country", "dtype": "object"},
        {"name": "sales", "dtype": "float64"}
    ]
    question = "What are the total sales in each country?"
    code = get_pandas_code(question, schema)
    print("Generated Code:\n", code)
