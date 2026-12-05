
from openai import OpenAI


print("Connecting to the server")
# Connect to Ollama running in GitHub Codespaces
client = OpenAI(
    base_url="https://symmetrical-umbrella-9p4994x6gpxhvjp-11434.app.github.dev/v1",
    api_key="ollama"  # Required by SDK, ignored by Ollama
)


print("Sending request to LLM")
# Send a request to Qwen
response = client.chat.completions.create(
    model="qwen3.5:2b",
    messages=[
        {
            "role": "system",
            "content": "You are my personal AI assistant called Niku AI. Be friendly, helpful and concise."
        },
        {
            "role": "user",
            "content": "Hello LLM! Introduce yourself."
        }
    ],
    temperature=0.7
)

# Print the response
print("Niku AI:")
print(response )
print("Niku says : ")
print(response.choices[0].message.content)
