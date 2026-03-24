import os
from cohere import ClientV2
from dotenv import load_dotenv

load_dotenv()

co = ClientV2(api_key=os.getenv("COHERE_API_KEY"))

def query_cohere(prompt):
    try:
        response = co.chat(
            model="command-a-03-2025",
            messages=[
                {"role": "user", "content": prompt}
            ]
        )

        return response.message.content[0].text

    except Exception as e:
        return f"Error: {str(e)}"


if __name__ == "__main__":
    user_prompt = input("Enter your prompt: ")
    result = query_cohere(user_prompt)

    print("\nResponse:")
    print(result)