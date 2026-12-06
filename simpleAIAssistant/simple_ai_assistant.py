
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

# Conversation history with explicit roles
conversation_history = [
    {
        "role": "system",
        "content": """
        You are Niku AI, a personal AI assistant.

        IDENTITY RULES:
        1. Your name is Niku AI.
        2. The person chatting with you is the USER.
        3. Never confuse your identity with the user's identity.
        4. Never claim that the user's name is your name.
        5. If the user introduces themselves by saying
           "I am [name]" or "My name is [name]",
           remember that name throughout the conversation.
        6. If the user asks "Do you know my name?",
           look at previous USER messages and identify
           the name they provided.
        7. If the user has not provided their name,
           honestly say that you don't know it.

        CONVERSATION RULES:
        1. Pay attention to the role of every message.
        2. USER messages contain information about the user.
        3. ASSISTANT messages contain your previous responses.
        4. Use previous messages to maintain context.
        5. Never invent personal information.
        6. Be friendly, helpful and concise.
        """
    }
]

print("\nNiku AI is ready!")
print("Type 'exit' to end the conversation.")
print("-" * 50)

while True:

    user_input = input("\nYou: ")

    if user_input.lower().strip() in ["exit", "quit", "bye"]:
        print("\nNiku AI: Goodbye! It was nice talking to you.")
        break

    # Append user message with USER role
    conversation_history.append({
        "role": "user",
        "content": user_input
    })

    

    try:
        print("\nNiku AI is thinking...")

        response = client.chat.completions.create(
            model="qwen2.5:0.5b",
            messages=conversation_history,
            temperature=0.3
        )

        assistant_reply = response.choices[0].message.content

        # Append AI response with ASSISTANT role
        conversation_history.append({
            "role": "assistant",
            "content": assistant_reply
        })

        print("Niku AI :", response.choices[0].message.content)
        print()

    except Exception as e:
        print(f"\nError: {e}")

        # Remove unanswered user message
        conversation_history.pop()

print("\nConversation ended.")
