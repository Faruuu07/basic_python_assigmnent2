import os
import requests
from dotenv import load_dotenv

load_dotenv()

API_URL = "https://router.huggingface.co/hf-inference/models/distilgpt2"

headers = {
    "Authorization": f"Bearer {os.getenv('HUGGINGFACE_API_KEY')}",
    "Content-Type": "application/json"
}

def query_huggingface(prompt):
    try:
        payload = {"inputs": prompt}

        response = requests.post(API_URL, headers=headers, json=payload)

        if response.status_code != 200:
            return f"Error: {response.text}"

        data = response.json()

        if isinstance(data, list):
            return data[0].get("generated_text", "No response")

        return data

    except Exception as e:
        return f"Error: {str(e)}"


if __name__ == "__main__":
    user_prompt = input("Enter your prompt: ")
    result = query_huggingface(user_prompt)

    print("\nResponse:")
    print(result)