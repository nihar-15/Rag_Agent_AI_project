
from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

print("Connecting to the server...")

client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)

print("Connected successfully!")

print("\nNiku AI: Hello! How can I help you?")
print("Type 'bye' to exit.\n")

while True:

    user_input = input("You: ").strip()

    if user_input.lower() == "bye":
        print("Niku AI: Goodbye! Have a great day!")
        break

    print("Sending request to LLM...")

    try:
        response = client.chat.completions.create(
            model=os.getenv("MODEL_QWEN"),
            messages=[
                {
                    "role": "system",
                    "content": "You are my personal AI assistant called Niku AI. Be friendly, helpful and concise."
                },
                {
                    "role": "user",
                    "content": user_input
                }
            ],
            temperature=0.7
        )

        print("Niku AI :", response.choices[0].message.content)
        print()

    except Exception as e:
        print("Error:", e)
